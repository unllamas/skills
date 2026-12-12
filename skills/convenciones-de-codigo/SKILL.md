---
name: convenciones-de-codigo
description: Convenciones de base para cualquier repo. Cubre idioma (código en inglés, documentación y textos en el idioma del equipo), dónde va cada archivo en un monorepo, reutilizar antes de crear, no silenciar reglas, decir el costo de cada servicio nuevo, commits con solo los archivos de la tarea y documentar el proceso en el mismo commit. Usar antes de crear un archivo, paquete o dependencia, antes de proponer una CI o un servicio, y al empezar cualquier cambio de código.
---

# Convenciones de código

Esta skill hace UNA cosa: que el código nuevo se parezca al que ya está y caiga en el lugar correcto.

## Postura

No es una guía de estilo de un lenguaje, sino las reglas que se repiten en cualquier proyecto. Un agente tiende a crear antes que buscar, a silenciar una regla antes que entenderla y a sumar un servicio sin decir cuánto cuesta. Cada una de esas cosas deja el repo un poco más difícil de mantener.

## Reglas duras

1. **Código en inglés, todo lo demás en el idioma del equipo.**
2. **Los contratos públicos no se renombran** sin un plan de migración.
3. **Antes de crear, buscá lo que ya existe**: helper, componente, dependencia o credencial.
4. **Ninguna regla se silencia sin motivo**, ni se bajan umbrales de la CI, ni se saltean hooks.
5. **Antes de proponer un servicio o una CI, decí cuánto cuesta.**
6. **En el commit, solo los archivos de la tarea.** Si cambia un proceso, su documento y su skill van en el mismo commit.
7. **Antes de dar algo por terminado**, corré lint, tipos y tests, más el chequeo visual si hay interfaz. Anotá cada resultado. Si uno no se pudo correr, decí cuál y por qué.

## Idioma

- **En inglés va el código**: variables, funciones, tipos, nombres de archivo de código, ids de eventos y comentarios técnicos breves.
- **En el idioma del equipo va todo lo demás**: documentación, README, instrucciones para agentes, skills, textos que ve la gente, rutas públicas y la descripción de los commits. En Conventional Commits, el tipo y el ámbito siguen en inglés.
- **Los contratos públicos no se renombran.** Columnas de un CSV publicado, campos de una API pública o rutas indexadas se cambian solo con un plan de migración y un `BREAKING CHANGE`.
- **Lo viejo se migra al tocarlo.** Si un archivo está en otro idioma o con otra convención, se pasa a la nueva cuando se lo edita, sin refactors masivos de pasada.
- **Las respuestas del agente van en el idioma de quien escribe.**

## Dónde va cada cosa

Antes de crear un archivo, respondé en orden:

1. **¿Es genérico?** Si no usa router, analítica ni datos del producto, va al paquete compartido (por ejemplo `packages/ui`).
2. **¿Es de una sola feature?** Va a su carpeta: `features/<feature>/{api,components,hooks,utils}`.
3. **¿Lo comparten varias features?** Va a `components/` (o `lib/`) de la app.
4. **¿Es lógica sin interfaz?** Va a `lib/` o a la raíz de `src`, nunca adentro de un componente.
5. **`pages/` (o `routes/`) tiene solo páginas de ruta**: archivos cortos que arman componentes.
6. **Archivos en `kebab-case`**, imports con alias (`@/`) y sin barrels.
7. **Los datos derivados se calculan en el build o en el servidor**, no en el navegador. El cliente lee algo chico y ya armado.

Si una regla de arquitectura molesta, el código va en otro lugar. La regla no se cambia.

## Reutilizar antes de crear

- Antes de escribir un helper, buscá con `grep -rn` si ya existe uno para formatear, parsear, esperar o pedir datos.
- Antes de armar un botón, una card o un campo a mano, usá el componente del paquete. Si falta uno, se agrega al paquete y no a la página.
- Antes de sumar una dependencia, comprobá que no la cubre una que ya está, y que está mantenida.
- Antes de pedir una credencial o crear una integración, buscá la que ya está configurada.

## No silenciar reglas

- Nada de `// @ts-ignore`, `eslint-disable` ni `biome-ignore` sin motivo. Si hace falta una excepción, que lleve la regla y el motivo: `// biome-ignore lint/x: <motivo>`.
- No se bajan los umbrales de la CI para que pase.
- Los hooks de git no se saltean (`--no-verify`).

## Costo

Antes de proponer una CI, un workflow programado, una función, una base o un servicio, **decí cuánto gasta y de qué cupo** (minutos de CI, builds, invocaciones, almacenamiento, eventos).

- Lo que puede ser estático se genera en el build.
- Una CI nueva corre solo con los `paths:` que la justifican.
- Un cron, con la frecuencia mínima que sirve.
- Nada pago sin acordarlo.

## Commits

- **Solo los archivos de la tarea**: `git add <rutas>`. Nunca `git add -A` si puede haber trabajo de otro agente en curso.
- **Un commit por entrega**, con un cuerpo que explique qué cambia y por qué.
- **El formato** está en `ramas-y-releases`.
- **Si cambia un proceso, su documento y su skill se actualizan en el mismo commit.** Si es un proceso nuevo, va con su documento, su skill y su entrada en las instrucciones del repo.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Comentarios y docs en inglés en un equipo hispanohablante | Código en inglés y el resto en el idioma del equipo |
| Renombra una columna publicada "para que quede prolijo" | No se toca sin un plan de migración |
| Escribe un helper que ya existe | Buscarlo antes |
| Arma un botón con clases sueltas | Usar el componente compartido |
| `// @ts-ignore` para que compile | Arreglar el tipo, o justificar la excepción |
| Propone un cron cada 5 minutos sin decir el costo | Costo y frecuencia mínima |
| `git add -A` | `git add` de las rutas de la tarea |
| Cambia un proceso y no su documento | Los dos en el mismo commit |
