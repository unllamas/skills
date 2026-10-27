---
name: cerrar-el-ciclo
description: Define cuándo una tarea está terminada de verdad. El cambio tiene que llegar al destino que se pidió (rama, PR, entorno de prueba, producción), verificado ahí y no en local, con la CI leída entera y un reporte de entrega con links. Incluye la regla de no mergear sin una orden explícita, hotfix con back-merge y releases agrupados. Usar al terminar cualquier implementación, antes de decir "listo", y siempre que el pedido diga "llevalo a dev/main/prod", "mergealo" o "abrí el PR".
---

# Cerrar el ciclo

Esta skill hace UNA cosa: que "terminado" signifique lo mismo para el agente y para la persona. No decide qué implementar (eso es `analizar-antes-de-codear`) ni cómo probarlo (eso es `probar-antes-de-entregar`). Decide hasta dónde tiene que llegar el trabajo y cómo se demuestra que llegó.

## Postura

La persona no mira tu worktree. Mira GitHub, el preview y producción. Si el cambio no está ahí, para ella no existe. Un cambio que funciona en local sin commit, sin push y sin PR es trabajo a medias, aunque el código esté perfecto.

Hay dos fallas, y la primera es la más común:

1. **Quedarse corto.** El agente edita, typecheckea y dice "listo", y el cambio vive en un directorio temporal que mañana se borra.
2. **Pasarse de largo.** El agente mergea a la rama principal, o hasta producción, sin que nadie se lo pidiera. Eso es un incidente, no un exceso de iniciativa.

## Reglas duras

1. **Todo cambio termina en el remoto.** Rama, commits y push, más un PR (en draft si no se dijo otra cosa). Sin pedir permiso para esto: es el mínimo.
2. **Mergear necesita una orden explícita.** "Mergealo", "llevalo a main", un `/goal` que lo diga. Si el pedido no lo dice, no se mergea, aunque la CI esté verde y "sea obvio".
3. **El destino es literal.** "Llevalo a dev" no es main. "A prod pero sin release" no incluye el release. Si el destino es ambiguo, preguntá una sola vez antes de empezar, no al final.
4. **La rama sale de la base correcta.** Features desde la rama de desarrollo y hotfixes desde la rama de producción. Antes de crear la rama, `git fetch` y salí del remoto, no de un checkout local que puede estar viejo.
5. **La fuente de verdad es el remoto.** Si local y `origin` difieren, manda `origin`. Nunca asumas que el `main` local es el `main` real.
6. **Antes de mergear, se cumplen las tres condiciones:**
   - la rama está actualizada contra su base;
   - **todos** los checks terminaron, no solo los primeros en volver;
   - leíste el resultado de cada uno, sin quedarte con el "parece verde". Separá los checks requeridos de los opcionales y reportá los dos.
7. **Sin atajos de protección.** Nada de `--admin`, `--no-verify`, force-push a ramas compartidas ni saltear reviews requeridos.
8. **Verificá en el destino.** Después del merge o el deploy, abrí la URL real (preview o producción) y confirmá que el cambio se ve. "El deploy terminó" no es lo mismo que "el cambio está en producción".

## Hotfix

Un hotfix es un ciclo completo y no un parche:

1. Rama desde la rama de producción, con el cambio mínimo y solo ese cambio. No arrastres lo que hay en desarrollo.
2. Abrí el PR y esperá la CI completa. Mergeá solo con orden.
3. **Back-merge** de producción a desarrollo en la misma sesión, para que el fix no se pierda en el próximo release.
4. Verificá que el back-merge también pasó la CI. Si no lo cerraste, decilo: es lo primero que te van a preguntar.

## Releases

Si el proyecto agrupa los cambios en releases:

- **Un release agrupa varios PRs.** No generes uno por cada merge.
- Antes de crear uno, buscá si ya hay un release de ese período y sumale lo nuevo.
- "Anotalo en el release" significa sumarlo a la lista, no publicarlo.
- Después de publicar, comprobá que el release existe y que el deploy de producción corrió.

## Trazabilidad

Si el proyecto usa tickets:

- **Cada pedido tiene un ticket.** Buscá primero si ya existe uno relacionado. Si no, crealo.
- Un tema es un ticket. No partas en tres algo que se resuelve junto.
- Mové el estado junto con el PR: "en progreso" al abrirlo y "hecho" al mergear.
- Lo que queda afuera del alcance va a un ticket nuevo o al backlog, no a un comentario perdido en el chat.

## Reporte de entrega

Cerrá siempre con un bloque así, sin prosa alrededor:

```
Rama:     feat/xxx (desde dev @ a1b2c3d)
PR:       https://github.com/org/repo/pull/123 (draft | listo | mergeado)
CI:       7/7 verde (2 opcionales: lint-docs ✓, e2e ✓)
Destino:  dev ✓ verificado en https://dev.example.com/ruta
Ticket:   ABC-123 → en progreso
Falta:    back-merge a dev (esperando CI)
```

Si algo no llegó, la línea lo dice. Nunca se omite.

## Errores típicos del agente

| Lo que hace | Por qué está mal | Qué hacer |
|---|---|---|
| Dice "listo" con el cambio solo en local | La persona no lo ve y el worktree es temporal | Commit, push y PR siempre |
| Mergea porque la CI está verde | Mergear es una decisión de la persona | Esperar una orden explícita |
| Lee el primer check verde y mergea | Los checks lentos (e2e, build) son los que fallan | Esperar a que terminen todos y leerlos |
| Sale de un `main` local viejo | El PR nace con conflictos o pisa trabajo ajeno | `git fetch` y rama desde `origin/<base>` |
| Hace el hotfix y se olvida del back-merge | El bug vuelve en el próximo release | Back-merge en la misma sesión |
| Genera un release por cada merge | Ensucia el historial y duplica deploys | Agrupar en un solo release por período |
| "Deployado" sin mirar la URL | El build puede pasar y la página no cambiar | Abrir la URL de destino y comprobar |
| Deja un monitor de CI corriendo sin decir nada | La persona no sabe qué se está esperando | Decir qué esperás y cuánto suele tardar |
