---
name: declarar-llamadas-a-api
description: Declara cada llamada a la API de un front en React una sola vez, en su archivo, con schema, función que pide y hook de caché, sobre un cliente único. Usar cuando se pide, crea, edita o borra un dato del servidor, o aparece un fetch dentro de un componente.
---

# Declarar llamadas a la API

Esta skill hace UNA cosa: que cada endpoint que usa el front esté declarado una sola vez, tipado y con su caché, y que ningún componente hable con el servidor por su cuenta. En qué carpeta va cada archivo está en `convenciones-de-codigo`.

## Postura

Un componente que hace `fetch` dentro de un `useEffect` tiene que resolver solo la carga, el error, la caché, los reintentos y la carrera entre dos pedidos, y casi siempre resuelve solo la carga. Si otro componente necesita el mismo dato, copia la URL y lo pide de nuevo. Cuando el backend cambia un campo, nadie sabe cuántos lugares tocar.

La salida es declarar la llamada aparte, como un contrato: qué manda, qué recibe, con qué clave se guarda y qué invalida. El componente solo usa un hook. Así la lista de endpoints del front es la lista de archivos de `api/`, y un cambio en el backend se arregla en un lugar.

Supone React con TanStack Query (react-query) y un cliente HTTP (fetch, axios o ky). Con SWR, Apollo o urql la forma es la misma y cambian los nombres. Sale de la capa de API de [bulletproof-react](https://github.com/alan2207/bulletproof-react) (MIT).

## Reglas duras

1. **Un solo cliente de API**, configurado en `lib/api-client.ts`, con la URL base, los headers y las credenciales. Nadie más llama a `fetch` ni crea otra instancia de axios.
2. **Un archivo por endpoint**, con el nombre de la acción en `kebab-case`: `features/<feature>/api/get-discussions.ts`, `create-discussion.ts`. Si varias features usan el mismo endpoint, va en `src/api/`.
3. **Cada archivo trae tres piezas**, en este orden: el schema y los tipos, la función que pide y el hook. Ninguna se declara en el componente.
4. **Los componentes no conocen URLs.** Usan el hook. Una URL fuera de `api/` es un error.
5. **Las claves de caché salen de una sola función** (`getXQueryOptions`). Nunca se escribe `['discussions']` a mano en otro archivo.
6. **Cada mutación invalida lo que cambia**, usando la clave de esas `queryOptions`. Si la invalidación queda a cargo de quien llama, alguien la va a olvidar.
7. **Los errores de red se manejan en el interceptor del cliente**: el toast, el 401 y el refresco del token. El componente no repite un `try/catch` para mostrar el mismo mensaje.
8. **Lo que entra se valida con el schema.** Lo que vuelve se tipa siempre y se valida con el schema (`schema.parse`) cuando la API no la controla el equipo.

## Forma de cada archivo

### El cliente

```ts
// lib/api-client.ts
export const api = Axios.create({ baseURL: env.API_URL, withCredentials: true });

api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    notify({ type: 'error', message: error.response?.data?.message ?? error.message });
    if (error.response?.status === 401) redirectToLogin();
    return Promise.reject(error);
  },
);
```

Devuelve `response.data`, así las funciones que piden devuelven el dato y no la respuesta entera.

### Una consulta

```ts
// features/discussions/api/get-discussions.ts
export const getDiscussions = (page = 1): Promise<{ data: Discussion[]; meta: Meta }> =>
  api.get('/discussions', { params: { page } });

export const getDiscussionsQueryOptions = ({ page }: { page?: number } = {}) =>
  queryOptions({
    queryKey: page ? ['discussions', { page }] : ['discussions'],
    queryFn: () => getDiscussions(page),
  });

export const useDiscussions = ({ page, queryConfig }: UseDiscussionsOptions = {}) =>
  useQuery({ ...getDiscussionsQueryOptions({ page }), ...queryConfig });
```

- La clave empieza por el recurso (`'discussions'`) y después los parámetros. Así invalidar `['discussions']` limpia todas las páginas.
- `queryConfig` deja pasar opciones como `enabled` o `staleTime`, pero no la clave ni la función: su tipo las excluye (`Omit<…, 'queryKey' | 'queryFn'>`).
- Las mismas `queryOptions` sirven para precargar: `queryClient.prefetchQuery(getDiscussionQueryOptions(id))` al pasar el mouse por un link, o en el loader de la ruta.

### Una mutación

```ts
// features/discussions/api/create-discussion.ts
export const createDiscussionInputSchema = z.object({
  title: z.string().min(1, 'Required'),
  body: z.string().min(1, 'Required'),
});
export type CreateDiscussionInput = z.infer<typeof createDiscussionInputSchema>;

export const createDiscussion = ({ data }: { data: CreateDiscussionInput }): Promise<Discussion> =>
  api.post('/discussions', data);

export const useCreateDiscussion = ({ mutationConfig }: UseCreateDiscussionOptions = {}) => {
  const queryClient = useQueryClient();
  const { onSuccess, ...restConfig } = mutationConfig ?? {};

  return useMutation({
    onSuccess: (...args) => {
      queryClient.invalidateQueries({ queryKey: getDiscussionsQueryOptions().queryKey });
      onSuccess?.(...args);
    },
    ...restConfig,
    mutationFn: createDiscussion,
  });
};
```

- El schema de entrada es el mismo que usa el formulario (`resolver: zodResolver(createDiscussionInputSchema)`). No hay dos validaciones que puedan diferir.
- El `onSuccess` de quien llama (cerrar el modal, mostrar "creada") corre después de invalidar, no en su lugar.
- `mutationFn` va al final para que nadie la pise desde afuera.

### El componente

```tsx
const discussions = useDiscussions({ page });
const createDiscussion = useCreateDiscussion({
  mutationConfig: { onSuccess: () => close() },
});
```

Nada de URLs, claves ni invalidaciones.

## Flujo

Para sumar un endpoint:

1. **Buscá si ya existe.** `grep -rn "'/discussions" src/` y `ls src/features/*/api src/api`. Si existe, usalo o extendelo.
2. **Escribí el schema y los tipos** a partir de lo que devuelve la API de verdad (la documentación, el tipo del backend o una respuesta real), no de lo que el componente espera.
3. **Escribí la función que pide** con el cliente único.
4. **Escribí las `queryOptions` y el hook**, o el hook de mutación con su invalidación.
5. **Decí qué invalida cada mutación.** Crear o borrar invalida la lista. Editar invalida la lista y el detalle.
6. **Recién después, el componente**, usando solo el hook.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| `useEffect` + `fetch` + `useState` dentro del componente | Función que pide + hook de query en `api/` |
| Copia la URL en otro componente para pedir lo mismo | Reusar el hook que ya existe |
| Escribe `['discussions']` a mano para invalidar | `getDiscussionsQueryOptions().queryKey` |
| Crea o borra y la lista sigue mostrando lo viejo | La mutación invalida la lista en su `onSuccess` |
| Pone `invalidateQueries` en el componente que llama | Adentro del hook de mutación, para que nadie lo olvide |
| El `onSuccess` de quien llama pisa el del hook | Separarlo y llamarlo después de invalidar |
| Un `try/catch` en cada componente para mostrar el error | El interceptor del cliente muestra el toast y maneja el 401 |
| Crea otra instancia de axios "para este caso" | Configurar el cliente único o pasar opciones al pedido |
| Tipa la respuesta como `any` o con lo que el componente necesita | El tipo real de la API, y `schema.parse` si la API no es del equipo |
| Un schema en el formulario y otro distinto en la llamada | Un solo schema exportado desde el archivo de la API |
| Guarda la respuesta en un store global para "tenerla a mano" | La caché del hook ya la comparte; usar el hook donde haga falta |
