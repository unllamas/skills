# Entrega

Cómo se convierte el trabajo verificado en un PR listo para revisar, qué queda en manos de la persona y cómo se cierra la tarea. Corresponde a las etapas 8 y 9 del ciclo.

La implementación de referencia es **GitHub** (Pull Requests e Issues). Los comandos de ejemplo usan la CLI `gh`; con otra herramienta, el paso es el mismo.

## 1. Convención de commits

Seguí, en este orden: la convención que fija el repo en su documentación o en sus checks, `commits.convention` en `.ciclo-de-una-tarea.yml`, y el estilo de los commits recientes.

Si no hay ninguna, usá:

- Un asunto corto, en imperativo, que diga qué cambia, sin punto final.
- Un cuerpo, si hace falta, que diga por qué cambia.
- Una referencia al issue en el asunto o en el cuerpo, según la costumbre del repo.

Si el repo mergea con squash, el título del PR suele terminar siendo el commit: escribilo con la misma convención.

## 2. Antes de abrir el PR

- [ ] La verificación está hecha y reportada ([verificacion.md](verificacion.md)).
- [ ] La rama está al día con la base ([flujo-de-git.md](flujo-de-git.md), sección 6).
- [ ] El diff final está revisado y solo tiene lo de la tarea.
- [ ] No hay secretos ni datos personales en el diff ni en los mensajes.
- [ ] Todo está commiteado y pusheado.

## 3. Crear el PR

- **Base:** la rama base que descubriste en [flujo-de-git.md](flujo-de-git.md), sección 2. Nunca una por defecto supuesta.
- **Título:** con la convención del repo.
- **Cuerpo:** si el repo tiene su propia plantilla de PR (por ejemplo, en `.github/`), esa tiene prioridad, y también la que indique `pull_requests.template` en la configuración. Si no hay ninguna, usá la [plantilla de esta skill](../plantillas/descripcion-del-pr.md).
- **Borrador (draft):** abrilo como borrador si falta algo para que se pueda revisar (un check en rojo, una decisión pendiente). Pasalo a listo cuando lo esté, y decilo.

```sh
git push -u <remoto> <rama>
gh pr create --base <base> --head <rama> --title "<título>" --body-file <archivo-con-el-cuerpo>
# como borrador: agregar --draft
```

## 4. Vincular el issue

- Poné una palabra de cierre en el cuerpo del PR (`Closes #<número>`, `Fixes #<número>`) **solo si el PR apunta a la rama por defecto del repo**. GitHub cierra el issue automáticamente solo cuando el PR entra en esa rama.
- Si la base es otra rama, usá una referencia sin cierre (`Refs #<número>`) y cerrá el issue a mano cuando el cambio llegue a destino (sección 9).
- Si el issue está en otro repo, usá la forma completa: `<dueño>/<repo>#<número>`.
- Dejá un comentario en el issue con el link al PR ([gestion-de-tareas.md](gestion-de-tareas.md), sección 8).

## 5. La descripción del PR

El issue da el contexto. El PR sirve para validar la implementación: qué se modificó, qué no, qué validaciones se corrieron y cómo salió la CI. Está escrito para alguien que no vio la conversación. Dice:

- **Issue relacionado**, con el link.
- **Problema:** qué pasaba o qué faltaba, y la causa raíz si era un bug.
- **Solución:** el enfoque y por qué se eligió.
- **Cambios principales:** los archivos o componentes, agrupados por intención.
- **Qué no se modificó:** lo que alguien podría esperar que cambie y no cambió, o que se dejó igual a propósito (comportamientos, contratos, partes cercanas al cambio).
- **Verificación:** la tabla de [verificacion.md](verificacion.md), sección 8, con lo que pasó, lo que falló y lo que no se pudo correr, y el estado de la CI cuando termine.
- **Limitaciones y pendientes:** lo que quedó afuera, los paliativos, los issues de seguimiento propuestos.
- **Qué revisar:** dónde conviene mirar con más atención y qué decisiones necesitan una opinión.

No marques casillas que no comprobaste. No escribas "probado" si no lo probaste.

## 6. Revisión

- Pedí revisión a quien corresponda: lo que diga `pull_requests.reviewers` en la configuración, el archivo de responsables del código (por ejemplo, `CODEOWNERS`) o la persona que pidió la tarea.
- Respondé cada comentario: con un commit que lo resuelve o con una explicación de por qué no. No marques como resueltos los hilos de otras personas, salvo que el repo lo haga así.
- Después de cada ronda, volvé a verificar lo afectado y actualizá la descripción si cambió algo.
- No descartes revisiones, no pidas revisiones para "destrabar" un merge y no esquives los revisores obligatorios.

## 7. Aprobación humana y merge

El agente **no mergea por su cuenta**. Ni con la CI en verde, ni con aprobaciones, ni al final de una tarea larga, ni porque "seguro está bien".

- El merge lo decide una persona. Si la persona da una orden explícita ("mergealo", "mergeá el #<número>"), vale solo para ese PR, y el merge se hace con el método que use el repo (`merge.method` en la configuración o la convención documentada).
- Aun con la orden, nunca se usan permisos de administrador, auto-merge sin pedido, `--no-verify`, force push a la base ni nada que saltee revisiones obligatorias, checks requeridos o protecciones de rama.
- Antes de mergear con la orden: la rama al día con la base, todos los checks terminados y leídos, y las revisiones obligatorias aprobadas. Si algo falta, no se mergea y se dice qué falta.
- Sin la orden, el PR queda abierto y listo, y la persona recibe el link.

## 8. Despliegue, permisos y secretos

- El agente **no despliega a producción**. Desplegar requiere la orden explícita de una persona y se hace con el proceso del proyecto (`deployment` en la configuración o la documentación del repo).
- Si el repo despliega solo al mergear, mergear es desplegar: aplica la misma regla.
- Los entornos de prueba o de vista previa que el repo crea automáticamente en cada PR no son un despliegue del agente. Se pueden usar para verificar.
- El agente no cambia permisos, secretos, variables protegidas ni configuración de acceso por su cuenta. Si la tarea lo necesita, lo dice, y lo hace una persona o lo hace el agente con una orden explícita para ese cambio. Ninguna configuración lo habilita.
- Las reglas de protección de ramas, los checks requeridos y las revisiones obligatorias no los cambia ni los saltea nunca, aunque haya una orden. Si hay que tocarlos, lo hace una persona.

## 9. Después del merge

Cuando una persona mergeó el PR:

1. **Verificá la integración**, si se puede: el cambio está en la base, la CI de la base pasó y, si hay un entorno donde se ve, el cambio está ahí.
2. **Cerrá el issue según la convención del repo.** Si no se cerró solo (sección 4), cerralo después de comprobar cada criterio de aceptación, con un comentario que diga qué se verificó y dónde. Los criterios que no se pudieron verificar se dicen, no se tildan.
3. **Limpiá el espacio de trabajo** de forma segura ([flujo-de-git.md](flujo-de-git.md), sección 9).
4. **Hacé el reporte final.**

Si el PR no se mergeó todavía, el ciclo termina en el reporte, con el PR esperando aprobación.

## 10. Reporte final

Cerrá con un bloque así, sin prosa alrededor:

```
Issue:         <link> (abierto | cerrado)
Rama:          <rama> (desde <remoto>/<base> @ <commit>)
PR:            <link> (borrador | esperando revisión | aprobado | mergeado)
Verificación:  <resumen: qué pasó, qué falló, qué no se pudo correr>
CI:            <estado de los checks obligatorios y opcionales>
Pendiente:     <qué falta y quién lo tiene que hacer> | nada
Seguimiento:   <issues propuestos o creados> | ninguno
Limpieza:      <hecha | pendiente hasta el merge>
```

Si algo no llegó, la línea lo dice. Ninguna línea se omite.
