---
name: estresar-componente
description: Probar un componente con el peor caso real de los propios datos del proyecto, por ejemplo el nombre más largo, el monto más grande, listas vacías o de uno, personas sin foto, campos faltantes o un ancho de 320 px. Se prueba en una página temporal de desarrollo que no se commitea, y se reporta lo que se rompe a la vista con su arreglo. Usar al crear o cambiar un componente que muestra datos variables, cuando piden "fijate si aguanta" o "probá casos raros", y al revisar la regla de una sola línea.
---

# Estresar un componente

Esta skill hace UNA cosa: mostrar qué se rompe cuando entran los datos reales más feos. Los componentes se arman con datos amables, y producción recibe lo peor. No rediseña ni opina de estética.

## 1. Un componente por vez

"La página de clientes" no es un componente. "La fila de la lista de clientes", sí. Si el pedido abarca varios, listalos y preguntá por cuál empezar. Decí en una oración qué recibe el componente, qué muestra y dónde vive.

## 2. Qué muestra y de dónde sale

Armá una tabla con cada valor visible:

| Campo | Tipo | De dónde viene | Límite | ¿Puede faltar? |
|---|---|---|---|---|

Incluí lo que se olvida: cantidades en los títulos, etiquetas, fechas relativas, la foto y el largo de la lista (también es un valor).

Los límites se buscan en el esquema de validación, la base, los tipos de la API o el `maxLength` del formulario. Si el frontend y el backend no coinciden, es un hallazgo en sí mismo.

## 3. El peor caso, de tus datos

**Nunca inventado.** `"aaaaaaaa…"` no prueba nada, y quien diseñó va a decir con razón "eso no pasa". El valor sale de los datos reales del proyecto, con una consulta o un script.

| Qué | Peor caso |
|---|---|
| Nombre de persona | El más largo real (apellidos compuestos) y uno muy corto |
| Organización, cargo, título | El más largo real |
| Email | El más largo real, sin espacios para cortar |
| Monto | El más grande real, 0 y negativo si el dato lo admite |
| Porcentaje | El desvío más grande real y 0% |
| Cantidad | 0, exactamente 1 (singular) y la mayor real |
| Lista | Vacía, un elemento y la más larga |
| Foto | Sin foto y una URL que no carga |
| Fecha | Faltante, la más vieja y hoy |
| Campo opcional | Faltante, sin que quede un "—" suelto ni un hueco |
| Texto traducido | El idioma que más se alarga |

Repartí los casos entre filas, como en los datos reales, en vez de juntar todo en la primera. Escribí la lista antes de armar la página, y decí qué ejes descartaste y por qué.

## 4. Página temporal

- Una ruta que existe solo en desarrollo (por ejemplo `/_estres`), con el **componente real** importado sin cambios.
- Un escenario debajo del otro, cada uno con su etiqueta, dentro de contenedores de 320 px y del ancho real donde vive el componente.
- Los datos entran como props. La página no agrega estilos, no cambia tokens y no se conecta a datos en vivo.
- **No se commitea.** Se borra cuando quien pidió dice que terminó. Después, comprobá que no quedó nada (`git status`, `grep -rn _estres`).

## 5. Mirar una vez y reportar

Sacá una captura con un navegador headless, o pasá la URL. Reportá solo lo que se ve roto, no lo que podría romperse.

| Escenario | Qué se ve | Causa | Arreglo |
|---|---|---|---|

Causas frecuentes:

| Se ve | Causa | Arreglo |
|---|---|---|
| El texto se sale de la caja | Falta `min-w-0` en la columna de texto | `min-w-0` y `truncate` |
| La flecha o el botón salen de la fila | El medio se come el espacio | `min-w-0` en el medio, `shrink-0` en la acción |
| Avatar o ícono aplastado | Se encoge dentro de un `flex` | `shrink-0` |
| Una etiqueta pasa a dos líneas | Se encoge | `whitespace-nowrap shrink-0` |
| Un monto se parte | Le falta `whitespace-nowrap` | Una línea, con la unidad aparte y en chico |
| "1 datos", "0 dato" | Plural fijo | Singular y plural según la cantidad |
| Números que bailan, columnas desalineadas | Cifras proporcionales | `tabular-nums` |
| `NaN`, `undefined`, `1284` sin separador | Número crudo | Formatear con la configuración regional y contemplar el faltante |
| Texto cortado sin forma de leerlo | Solo `truncate` | Texto completo en `title` o en el detalle |

Qué hacer con un valor largo se decide por campo. Un nombre que identifica puede ir en dos líneas, y lo secundario se corta. **Números, montos y fechas nunca se cortan.**

Cerrá con:

- lo que se rompió, lo más grave primero;
- las decisiones para quien pidió, una línea cada una y con recomendación;
- lo que aguantó.

"Todo aguantó" es un buen reporte.

## 6. Arreglar solo si se pide

Después de arreglar, volvé a mirar todos los escenarios, también el caso normal, para no romperlo.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Prueba con `"aaaa…"` de 500 caracteres | El valor real más largo, o el límite del esquema |
| Solo prueba texto largo | También vacío, uno, faltante, singular y sin foto |
| Edita el componente para forzar el caso | Cambiar los datos, no el componente |
| Commitea la página de estrés | Borrarla y comprobar que no quedó nada |
| Arregla todo sin preguntar | Reportar, y arreglar si se pide |
