<!--
Plantilla de PR. Va en .github/pull_request_template.md y vale para personas y agentes.
- Base: `dev` para todo lo nuevo; `main` solo para una publicación (desde `dev`) o un hotfix.
- Título en Conventional Commits 1.0.0: `<type>(<scope>): <description>`, todo en inglés salvo la descripción. Con squash, es el commit que queda.
- Marcá [x] lo que revisaste y tachá con ~~…~~ lo que no aplica, diciendo por qué. No borres ítems.
- Un agente completa cada punto mirando el diff (`git diff origin/dev...HEAD`) y corriendo los comandos, no de memoria.
-->

## Qué cambia y por qué

<!-- Dos o tres líneas, para alguien que no vio la conversación. Link al ticket o al pedido. -->

## Revisión del propio cambio

**Alcance**
- [ ] El diff tiene solo lo de esta tarea: nada de otra rama, ni archivos sueltos, ni lockfiles sin una dependencia nueva.
- [ ] La rama sale de `dev` (o de `main` si es un hotfix), está al día y el PR apunta a esa base.
- [ ] Si es un hotfix: el back merge a `dev` queda confirmado después del merge.
- [ ] El título sigue Conventional Commits. Si rompe un contrato, lleva `!` y explica la migración.

**Documentación**
- [ ] Si cambia un proceso, están actualizados su documento y su skill.
- [ ] Si cambian comandos, scripts o rutas, no quedó ninguna referencia vieja (`grep -rn`).

**Convenciones**
- [ ] Código en inglés; documentación y textos visibles en el idioma del equipo.
- [ ] Ningún secreto ni `.env*` en el diff.
- [ ] Si suma consumo (una CI, un workflow, un servicio), digo abajo cuánto gasta y de qué cupo.

**Interfaz** (si toca UI)
- [ ] Revisé el cambio con `revisar-cambio-de-interfaz` (veredicto abajo).
- [ ] Si arregla un patrón, lo busqué en todas las pantallas y listo dónde quedó aplicado.
- [ ] Las interacciones nuevas tienen su evento de analítica.
- [ ] Capturas en 375 px y 1280 px, light y dark.

## Cómo se verificó

| Comando | Resultado |
|---|---|
| lint | |
| typecheck | |
| tests | |
| Otro | |

Probado en el entorno de prueba: <!-- link o "no aplica" -->

## Riesgos y pendientes

<!-- Qué podría romperse, qué quedó afuera y qué mirar después de publicar. "Ninguno" también es una respuesta. -->
