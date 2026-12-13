# Gestión de tareas

Cómo se encuentra, se valida, se crea y se mantiene al día el issue que define una tarea. Corresponde a las etapas 1 y 2 del ciclo y al seguimiento del progreso en todas las demás.

La metodología habla de "issue" como la unidad de trabajo del gestor de tareas. La implementación de referencia es **GitHub Issues**, y todo lo específico de GitHub está en este archivo y en [entrega.md](entrega.md).

## La regla

Ninguna implementación empieza sin un issue que ya exista. No alcanza con un borrador ni con un issue "que se va a crear". El issue tiene que existir en el gestor de tareas del repo, y su número o su URL tienen que estar identificados.

## 1. Encontrar el issue

**Si la persona da un issue** (número, URL o título exacto), leelo entero: cuerpo, comentarios, labels, milestone, asignados, issues relacionados y PRs vinculados.

**Si no da ninguno**, buscalo antes de crear uno nuevo:

1. Sacá de la tarea dos o tres formulaciones distintas: el síntoma, el componente y el resultado esperado.
2. Buscá cada una entre los issues **abiertos y cerrados**.
3. Buscá también entre los PRs, abiertos y cerrados: alguien puede estar trabajando en lo mismo.
4. Si la persona mencionó un tablero, un milestone o una epic, mirá ahí.

Con GitHub:

```sh
gh issue view <número> --comments
gh issue list --state all --search "<palabras clave>" --limit 30
gh pr list --state all --search "<palabras clave>" --limit 30
```

Si no hay acceso al gestor (no hay CLI, ni token, ni permisos), decilo y pedile a la persona el issue. No sigas sin él.

## 2. Detectar duplicados

Dos issues son el mismo cuando buscan **el mismo resultado**, aunque usen otras palabras. Que se parezcan no alcanza.

| Lo que encontrás | Qué hacer |
|---|---|
| Un issue abierto que coincide | Usar ese. Si al issue le falta algo, proponer un comentario o una edición |
| Un issue abierto que cubre parte de la tarea | Mostrárselo a la persona y preguntar si se amplía ese o si se abre otro para el resto |
| Un issue cerrado como resuelto, y el problema volvió | Proponer uno nuevo que mencione al anterior como posible regresión |
| Un issue cerrado como "no se va a hacer" | No reabrirlo ni duplicarlo. Preguntarle a la persona |
| Un PR abierto de otra persona sobre lo mismo | Frenar y preguntar antes de tocar nada |
| Varios candidatos dudosos | Listarlos con su link y pedirle a la persona que elija |

## 3. Crear el issue

Si después de buscar no hay un issue adecuado, **crealo vos, sin esperar permiso**. El issue da el contexto que el PR no tiene que repetir: qué problema hay, por qué importa y qué se espera. Lleva:

- **Título**: corto, con lo que cambia o lo que falla, siguiendo las convenciones del repo si las tiene.
- **Problema**: qué pasa hoy o qué falta, en dos o tres líneas.
- **Alcance**: qué entra y, si ayuda, qué no entra.
- **Criterios de aceptación**: una lista verificable de cómo se sabe que está hecho.
- **Dependencias**: issues o decisiones de las que depende, si hay.
- **Metadata**: tipo, labels o milestone, solo si el repo ya los usa. No inventes labels nuevos.

Escribilo para alguien que no vio la conversación, con lo que dijo la persona y lo que encontraste al investigar, sin detalles de implementación: esos van en el PR. Si hay una ambigüedad material (sección 5), crealo igual, con la pregunta en una sección "Para definir", y preguntá antes de implementar.

Después de crearlo, leelo para confirmar que quedó bien, anotá su número y pasale el link a la persona. Recién ahí empieza la implementación.

```sh
gh issue create --title "<título>" --body-file <archivo-con-el-cuerpo>
```

## 4. Validar el issue

Antes de planificar, comprobá que el issue alcance para trabajar:

- [ ] Se entiende qué problema resuelve o qué resultado busca.
- [ ] El alcance está claro, o se puede deducir sin inventar.
- [ ] Hay criterios de aceptación, o se pueden proponer a partir del cuerpo.
- [ ] No está bloqueado por otro issue abierto.
- [ ] No está asignado a otra persona, o la persona que pidió la tarea sabe que lo está.
- [ ] Los comentarios no cambiaron ni cancelaron lo que pide el cuerpo.

## 5. Issues ambiguos o incompletos

Separá las ambigüedades **materiales** de las que no lo son. Una ambigüedad es material si cambia qué se construye, cómo se comporta para quien lo usa o qué se considera terminado.

- **Material**: preguntá antes de implementar. Hacé una pregunta concreta, con dos o tres opciones y tu recomendación.
- **No material** (un nombre interno, un detalle de estilo que fijan las convenciones del repo): decidí siguiendo las convenciones y dejalo escrito en el plan o en el PR.
- **Faltan los criterios de aceptación**: proponé criterios y pedí confirmación. Si la persona los aprueba, proponé sumarlos al issue.
- **El pedido de la persona contradice el issue**: no elijas por tu cuenta. Mostrá la diferencia y preguntá cuál vale. Si cambia el alcance, el issue se actualiza (con autorización) para que siga siendo la fuente de verdad.

No completes los huecos con suposiciones sin decirlas.

## 6. Alcance y criterios de aceptación

El issue define el alcance. Durante toda la tarea:

- Lo que piden los criterios entra. Lo que no piden, no entra, aunque sea una mejora obvia.
- Si en la mitad aparece algo que obliga a cambiar el alcance (el problema real es otro, falta una decisión), frená, explicalo y esperá una decisión. El cambio se registra en el issue.
- Los criterios de aceptación son lo que se verifica en la etapa 7 ([verificacion.md](verificacion.md)) y lo que se reporta en el PR.

## 7. Comentarios y dependencias

- **Comentarios**: leelos todos y en orden. Una decisión tomada en un comentario reemplaza a lo que dice el cuerpo. Si se contradicen, preguntá.
- **Issues relacionados**: mirá los vinculados, los padres y los sub-issues para entender el contexto. No los trabajes salvo que estén en el alcance.
- **Bloqueos**: si el issue depende de otro que sigue abierto, avisá antes de empezar. Implementar encima de algo que no existe genera trabajo que se tira.
- **Labels, milestone y asignados**: dan contexto (prioridad, área, quién es responsable). No los cambies salvo lo que permite la sección siguiente.

## 8. Actualizar el progreso

El agente puede actualizar sin pedir permiso:

- Crear el issue de la tarea cuando no existe (sección 3).
- Un comentario en el issue cuando empieza el trabajo, con la rama, y cuando abre el PR, con el link.
- El vínculo entre el PR y el issue ([entrega.md](entrega.md)).
- El estado "en progreso", si el repo usa un label, un tablero o un campo para eso y la convención está clara.
- Asignarse el issue, si el repo lo hace así y el issue no tiene a nadie asignado.

Necesita autorización para:

- Cerrar, reabrir o transferir el issue (el cierre normal está en [entrega.md](entrega.md)).
- Cambiar el título, el cuerpo, la prioridad, el milestone o a quién está asignado.
- Crear labels nuevos.

Los comentarios de progreso son cortos y útiles para alguien que retoma sin el chat: qué se hizo, qué se decidió, qué falta.

## 9. Hallazgos fuera de alcance

Si durante el trabajo aparece un bug o una mejora que no es parte del issue:

1. No lo arregles en esta rama.
2. Anotalo con la evidencia: dónde está, cómo se reproduce y por qué importa.
3. Al terminar, proponelo como issue de seguimiento, con un borrador como el de la sección 3, y pedí autorización antes de crearlo: a diferencia del issue de la tarea, este agrega trabajo que nadie pidió. Antes, buscá que no exista ya (sección 2).
4. Mencionalo en el PR, en "Limitaciones y pendientes".
