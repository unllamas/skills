---
name: revisar-cambio-de-interfaz
description: Revisión de solo lectura de un cambio de interfaz (una rama, cambios sin commitear o un PR) contra las reglas de diseño, mobile, accesibilidad, textos y movimiento. Busca lo que el cambio rompió, empeoró o dejó a medias, y devuelve una tabla con gravedad y veredicto. Usar antes de commitear un cambio de UI grande, al integrar lo que hizo un subagente, o cuando piden "revisá esto". Para críticas del sitio entero, ver `ui-para-gente-que-no-lee`.
---

# Revisar un cambio de interfaz

Esta skill hace UNA cosa: responder **"¿este cambio empeoró algo?"**, no "¿qué está mal en todo el sitio?".

## Postura

Un cambio de interfaz se rompe más por lo que se borra o se olvida que por lo que se agrega: un `aria-label` que desaparece, un estado vacío que nadie hizo, una pantalla hermana que quedó vieja. La revisión mira el diff y su alrededor, no el sitio entero. Bugs de lógica, tipos y seguridad son de la revisión de código general: si ves uno, nombralo una vez y seguí.

## Reglas duras

1. **Solo lectura.** No arregla, reporta. No cambia de rama ni usa `git stash`.
2. **Solo el diff y su radio de impacto.** Lockfiles, datos y archivos generados quedan afuera.
3. **Nunca revises el último commit por tu cuenta.** Si no hay un objetivo claro, se pregunta.
4. **Cada hallazgo con su línea** (`ruta/archivo.tsx:línea`), su gravedad y su estado.
5. **Lo que no se pudo mirar se marca "Sin verificar"**, no "se ve bien".
6. **Siempre hay veredicto**: `Bloquear` si queda algo de gravedad `Alta`, `Aprobar` si no.

## Flujo

### 1. Alcance

Sin un objetivo dado, se elige en este orden:

1. Si la rama tiene commits que la base no tiene: `git diff $(git merge-base origin/dev HEAD)` (en un hotfix, `origin/main`), más lo no commiteado. Decí cuántos commits y cuántos archivos sin commitear entraron.
2. Si solo hay cambios sin commitear, esos.
3. Si no hay nada, preguntá: el PR abierto de la rama, el último commit u otra rama.

### 2. Radio de impacto

Un archivo cambiado es una pista. Revisá las pantallas donde aparece: quién lo importa (un salto), y dos saltos si es un token global o un componente del paquete de UI compartido. Revisá cinco pantallas como máximo y decí cuántas quedaron sin revisar. Si hace falta verlas, sacá capturas de la copia actual con un navegador headless.

### 3. Leer lo que se borró

En cada `-` del diff, buscá señales que desaparecen sin reemplazo:

- `aria-label`, `alt` o un nombre accesible;
- un mínimo táctil (`min-h-11`, 44 px);
- protección de una línea (`truncate`, `min-w-0`, `shrink-0`, `whitespace-nowrap`);
- `focus-visible`, `motion-safe:` o `overscroll-contain`;
- el tamaño de 16 px en campos de mobile;
- el uso de un componente compartido reemplazado por clases sueltas.

Si el mismo efecto reaparece en otro lado del diff, no es regresión.

### 4. ¿Hace lo que dice?

Contra el pedido, el PR o el mensaje del commit, buscá lo que **falta**:

- **Estados**: vacío, cargando, error, sin foto, un solo elemento, 320 px y modo oscuro.
- **Variantes a medias**: hover sin `focus-visible`, o `active:` sin `disabled:`.
- **Pantallas hermanas**: algo agregado en una pantalla y no en las que tienen la misma forma.
- **Textos nuevos** que no coinciden con los nombres que ya usa el producto.

### 5. Chequeos rápidos en el diff

| Si aparece | Hallazgo |
|---|---|
| `<div onClick` o `<span onClick` | Usar `<button>` o un link |
| Botón, card o etiqueta armados con clases sueltas | Usar el componente compartido |
| Color fuera de los tokens (`blue-500`, un hex, `text-red-`) | Paleta de la marca y colores de estado |
| `transition-all`, o `duration-500` o más | Propiedad con nombre, 200 ms o menos |
| `outline-none` sin otro indicador de foco | Foco visible |
| `text-sm` o `text-xs` en `<input>`, `<textarea>` o `<select>` | 16 px en mobile, o iOS agranda la página |
| `h-` fijo en un contenedor de texto | `min-h-` |
| "acá", "ver más" suelto, "¡Ups!", "Algo salió mal", "exitosamente" | Ver `escribir-copy` |
| Card dentro de card, etiquetita sobre un título, gradiente | Ver `ui-para-gente-que-no-lee` |

## Formato del reporte

| Gravedad | Tema | Estado | Dónde | Antes | Después | Por qué |
|---|---|---|---|---|---|---|

- **Gravedad**:
  - `Alta`: impide una tarea, esconde algo a un lector de pantalla o rompe una regla que no se negocia.
  - `Media`: hace la tarea más difícil o inconsistente.
  - `Baja`: un detalle.
- **Estado**:
  - `Nuevo`: lo causó el cambio.
  - `Regresión`: empeoró algo que estaba bien.
  - `Previo`: ya estaba. Tres como máximo, al final.

Cerrá con el veredicto. Si no hay hallazgos: "Sin problemas de interfaz en este cambio", más lo que se revisó.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Revisa el sitio entero | Solo el diff y su radio de impacto |
| Arregla mientras revisa | Reportar. Se arregla solo si se pide |
| Revisa el último commit sin preguntar | Seguir el orden del alcance, y si no hay nada, preguntar |
| No mira lo que se borró | Leer cada `-` buscando señales perdidas |
| Veredicto sin tabla | Tabla con gravedad, estado y línea |
| "Se ve bien" sin captura | Captura, o marcar "Sin verificar" |
