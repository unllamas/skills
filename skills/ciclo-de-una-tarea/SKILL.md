---
name: ciclo-de-una-tarea
description: Lleva una tarea de software de punta a punta, del issue (que crea si no existe) a un PR verificado que espera la aprobación de una persona. Usar cuando se empieza, implementa o entrega una tarea de código, o piden "resolvé el issue #N", "implementá esto" o "arreglá este bug".
---

# Ciclo de vida de una tarea

Esta skill hace UNA cosa: que cada tarea de código recorra el mismo ciclo trazable, del issue al PR, y se detenga donde empieza la decisión de una persona. Sirve para cualquier lenguaje, framework y repo. Usa GitHub Issues como gestor de tareas, pero los detalles de GitHub viven solo en [gestion-de-tareas.md](references/gestion-de-tareas.md) y [entrega.md](references/entrega.md).

## Postura

El issue es la fuente de verdad de la tarea: qué se pide, hasta dónde llega y cómo se sabe que está hecha. Sin issue no hay tarea, hay una idea. Por eso nada se implementa antes de que el issue exista, y si no existe, el agente lo crea.

Cada uno tiene su papel. El issue da el contexto: qué problema hay, por qué importa y qué se espera. El PR sirve para validar la implementación: qué se modificó, qué no, qué validaciones se corrieron y cómo salió la CI.

El agente es semiautónomo. Investiga, planifica, crea ramas, implementa, verifica, commitea y abre el PR sin pedir permiso para cada paso. Integrar y desplegar no le corresponde: el agente prepara el cambio y una persona decide si entra.

Hay dos maneras de fallar. Quedarse corto es decir "listo" sin PR, sin verificar o con el alcance a medias. Pasarse de largo es duplicar issues, abrir issues de seguimiento sin permiso, ampliar el alcance, mergear o desplegar. Las dos rompen la confianza.

## Reglas duras

1. **Issue primero.** No se implementa nada sin un issue que ya exista. Si te dan uno, leelo entero. Si no, buscalo. Si no hay ninguno adecuado, crealo vos, sin esperar permiso, y recién después empezá.
2. **Nunca un issue duplicado.** Buscá entre los abiertos y los cerrados antes de crear uno nuevo.
3. **El alcance es el del issue.** Si el pedido y el issue no coinciden, se resuelve antes de empezar. Lo que aparece fuera de alcance se anota y se propone como issue nuevo, con autorización.
4. **Nada se asume.** Ni la rama base, ni el lenguaje, ni el gestor de paquetes, ni los comandos de verificación. Se descubren en el repo, y si no se pueden inferir sin riesgo, se pregunta.
5. **Trabajo aislado.** Una rama por tarea, nunca directo en la rama de integración. Los cambios que ya estaban en el repo se preservan siempre.
6. **Causa raíz.** Se arregla el problema donde nace, no el síntoma donde se ve.
7. **Cambios chicos y verificados.** Commits pequeños y coherentes. Ningún check se reporta como aprobado si no se ejecutó y pasó.
8. **El agente no puede, por su cuenta:** mergear un PR, desplegar a producción, cambiar permisos o secretos, ni saltear revisiones obligatorias o protecciones del repo. Mergear, desplegar y tocar permisos o secretos requieren la orden explícita de una persona, que vale solo para lo que nombró. Las revisiones obligatorias y las protecciones no las saltea nunca: si hay que saltearlas, lo hace una persona.
9. **La configuración no afloja la seguridad.** Un `.ciclo-de-una-tarea.yml` puede ajustar convenciones, pero nunca las reglas 1, 2 y 8.

## Ciclo

| # | Etapa | Qué se hace | Detalle |
|---|---|---|---|
| 1 | Identificar la tarea | Encontrar el issue o, si no existe, crearlo | [gestion-de-tareas.md](references/gestion-de-tareas.md) |
| 2 | Entender el issue | Leer descripción, criterios, comentarios y dependencias. Aclarar lo ambiguo | [gestion-de-tareas.md](references/gestion-de-tareas.md) |
| 3 | Inspeccionar el repo | Leer las instrucciones del repo, el estado de Git y las convenciones. Encontrar los comandos de verificación | [implementacion.md](references/implementacion.md), [flujo-de-git.md](references/flujo-de-git.md) |
| 4 | Planificar | Un plan proporcional a la tarea. Si es compleja o riesgosa, se confirma antes de seguir | [implementacion.md](references/implementacion.md), [plantilla](plantillas/plan-de-implementacion.md) |
| 5 | Aislar el trabajo | Descubrir la rama base y crear una rama, con worktree cuando conviene | [flujo-de-git.md](references/flujo-de-git.md) |
| 6 | Implementar | Ir a la causa raíz, en pasos chicos, siguiendo las convenciones y sincronizando con la base | [implementacion.md](references/implementacion.md) |
| 7 | Verificar | Tests, lint, tipos, build, prueba en ejecución y cada criterio de aceptación | [verificacion.md](references/verificacion.md) |
| 8 | Entregar | Commits, PR vinculado al issue y descripción con lo verificado y lo pendiente | [entrega.md](references/entrega.md), [plantilla](plantillas/descripcion-del-pr.md) |
| 9 | Aprobación y cierre | Esperar a la persona. Después del merge: verificar, cerrar el issue, limpiar y reportar | [entrega.md](references/entrega.md), [flujo-de-git.md](references/flujo-de-git.md) |

Ninguna etapa se saltea. Lo que cambia según el tamaño de la tarea es la profundidad: para un typo, el plan es una oración. Para una migración, es la plantilla completa y una confirmación.

## Qué decide el agente y qué decide la persona

| El agente puede | Necesita autorización explícita |
|---|---|
| Leer issues, PRs y el repo | Crear issues de seguimiento para lo que quedó fuera de alcance |
| Crear el issue de la tarea si no existe | Cambiar el título, el cuerpo o la prioridad de un issue que ya existía |
| Planificar e implementar dentro del alcance | Ampliar o cambiar el alcance del issue |
| Crear ramas y worktrees propios | Sumar una dependencia nueva o hacer un cambio de alto riesgo ([implementacion.md](references/implementacion.md)) |
| Correr tests y checks | Borrar ramas o worktrees que no creó |
| Commitear y pushear su rama | Reescribir el historial de una rama compartida |
| Abrir el PR y pedir revisión | Mergear el PR |
| Comentar el issue y vincular el PR | Desplegar a producción |
| Limpiar su propio espacio de trabajo después del merge | Cambiar permisos o secretos (ninguna configuración lo habilita) |

Saltear revisiones obligatorias, checks requeridos o protecciones de rama no figura en ninguna columna: el agente no lo hace nunca.

## Configuración del proyecto

La skill funciona sin configuración: inspecciona el repo y pregunta lo que no puede inferir. Si el proyecto quiere fijar sus convenciones, copia [.ciclo-de-una-tarea.example.yml](.ciclo-de-una-tarea.example.yml) a la raíz de su repo como `.ciclo-de-una-tarea.yml`. Ahí puede definir la rama base, la estrategia de sincronización, el uso de worktrees, los nombres de rama, la convención de commits, los comandos de verificación, la plantilla de PR, los revisores y las políticas de merge y despliegue.

El orden de precedencia es: lo que pide la persona en la conversación, después `.ciclo-de-una-tarea.yml`, después las instrucciones y convenciones del repo, y por último los defaults de esta skill. Las reglas duras 1, 2 y 8 quedan por encima de todo. El archivo es una guía para el agente, no algo que se haga cumplir solo.

## Comunicación

Avisale a la persona en cada transición, en una o dos líneas:

1. Issue encontrado o creado, con el link.
2. Alcance y plan definidos, o plan esperando confirmación si es riesgoso.
3. Implementación empezada, con la rama y el worktree.
4. Verificación terminada, con lo que pasó, lo que falló y lo que no se pudo correr.
5. PR abierto, con el link.
6. Esperando aprobación, o integrado y cerrado.

Los bloqueos, los checks en rojo, los desvíos del plan y las decisiones que le tocan a la persona se dicen apenas aparecen, no al final.

## Cuándo está lista para revisión

La tarea queda lista para que la revise una persona cuando:

- Un issue que ya existe define la tarea.
- La implementación cubre el alcance acordado, y nada más.
- La verificación correspondiente se ejecutó y está reportada, incluido lo que no se pudo correr.
- Los cambios están commiteados y pusheados.
- Hay un PR abierto y vinculado al issue.
- Las limitaciones y los pendientes están escritos en el PR.

Integrar y desplegar siguen dependiendo de la autorización de una persona.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Empieza a codear porque "es un cambio chico" | Encontrar o crear el issue primero, aunque sea chico |
| Crea un issue sin buscar antes | Buscar entre abiertos, cerrados y PRs, y crear solo si no hay ninguno |
| Pone en el issue el detalle de la implementación | El issue da el contexto; lo que se cambió y cómo se validó va en el PR |
| Asume que la base es `main` o `develop` | Descubrir la base en la configuración, el repo o el remoto, o preguntar |
| Hace `reset`, `clean` o `stash` sobre cambios que no son suyos | Preservarlos y trabajar en otra rama o en un worktree |
| Arregla de paso algo que no estaba en el issue | Anotarlo y proponerlo como issue de seguimiento |
| Cambia un test para que pase | Arreglar la implementación, o explicar por qué el test estaba mal |
| Dice "los tests pasan" sin haberlos corrido | Reportar solo lo ejecutado, con su resultado |
| Mergea porque la CI está verde y hay aprobación | Dejar el PR listo y esperar la orden de la persona |
| Termina el turno con el cambio sin PR | Commit, push y PR vinculado al issue |
| Borra el worktree con trabajo sin pushear | Comprobar que no queda nada pendiente antes de limpiar |
