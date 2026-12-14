# Changelog

Lo que cambió en las skills, día por día.

## 2026-12-14

### Agregado
- `declarar-llamadas-a-api`: cómo declarar cada llamada a la API en un front de React, con schema, función que pide y hook de TanStack Query en un archivo por endpoint, un cliente único que maneja los errores y mutaciones que invalidan lo que cambian. Es la primera de una sección nueva de skills para React.

## 2026-12-13

### Agregado
- `escribir-commits`: cómo escribir commits y títulos de PR con la estructura de Conventional Commits 1.0.0, todo en inglés salvo la descripción, para armar releases con el historial. Incluye qué hace cada tipo en las notas, el changelog y la versión, un workflow que etiqueta cada PR por tipo y la configuración para que las notas de GitHub salgan agrupadas.
- `ciclo-de-una-tarea`: el ciclo completo de una tarea, del issue al PR. No se implementa sin un issue (si no existe, el agente lo crea) y el merge y el despliegue los decide una persona. Incluye referencias por etapa, plantillas de plan y de PR, y una configuración opcional por proyecto.

### Cambiado
- `ramas-y-releases` deja el detalle de los commits en `escribir-commits`, y el workflow que valida el título del PR se mudó ahí.
- `escribir-issues`: si una tarea de código no tiene issue, el agente lo crea sin esperar el ok. Los issues de seguimiento y los cambios a issues que ya existen siguen esperando la confirmación.

## 2026-12-12

### Agregado
- `releases-y-changelog`: un release de GitHub por día y un `CHANGELOG.md` escrito a mano, con su plantilla.
- Las skills se encuentran desde `.agents/skills` y `.claude/skills`, y las instrucciones del repo están en un solo `AGENTS.md`.

### Cambiado
- Todas las descriptions siguen el mismo molde, «qué hace» + «Usar cuando…», con 300 caracteres como máximo.
- `ramas-y-releases` queda solo con ramas, PRs, publicación, hotfix y back merge. El release del día pasó a `releases-y-changelog`.
- Todas las skills tienen el mismo esqueleto: Postura, Reglas duras y Errores típicos del agente. `estresar-componente`, `revisar-cambio-de-interfaz`, `seo-y-geo` y `convenciones-de-codigo` se reescribieron con esa forma.

## 2026-12-08

### Agregado
- `escribir-issues`: tipo, labels de área, títulos y cuerpo de cada issue.
- `cerrar-el-ciclo` pide verificar los criterios antes de cerrar, y `ramas-y-releases` dice qué confirmar al publicar.
- `ui-para-gente-que-no-lee` suma reglas para formularios.

### Arreglado
- `analizar-antes-de-codear` no se cargaba porque su frontmatter no era YAML válido.

## 2026-10-26

### Agregado
- Las primeras 14 skills en español.
- `ramas-y-releases` y cuatro skills más de interfaz, código y SEO.
