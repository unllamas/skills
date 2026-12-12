---
name: cerrar-el-ciclo
description: Define cuándo una tarea está terminada de verdad. El cambio tiene que llegar al destino que se pidió (PR, entorno de prueba, producción), verificado ahí, con la CI leída entera, el ticket al día y un reporte de entrega con links. El turno no se cierra esperando. Usar al terminar cualquier implementación, antes de decir "listo", y siempre que el pedido diga "llevalo a…", "mergealo" o "abrí el PR". Las reglas de ramas, merges y hotfix están en `ramas-y-releases`, y las de releases en `releases-y-changelog`.
---

# Cerrar el ciclo

Esta skill hace UNA cosa: que "terminado" signifique lo mismo para el agente y para la persona. No decide qué implementar (eso es `analizar-antes-de-codear`), ni cómo probarlo (`probar-antes-de-entregar`), ni por qué rama entra (`ramas-y-releases`). Decide hasta dónde tiene que llegar el trabajo y cómo se demuestra que llegó.

## Postura

La persona no mira tu copia de trabajo. Mira GitHub, el entorno de prueba y producción. Si el cambio no está ahí, para ella no existe. Un cambio sin commit, sin push y sin PR es trabajo a medias, aunque el código esté perfecto.

Hay dos fallas, y la primera es la más común:

1. **Quedarse corto.** El agente edita, typecheckea y dice "listo", y el cambio no está en ningún lado donde alguien lo pueda ver.
2. **Pasarse de largo.** El agente mergea o publica sin que nadie se lo pidiera. Eso es un incidente, no un exceso de iniciativa.

## Reglas duras

1. **El mínimo es un PR.** Rama, commits, push y PR, sin pedir permiso. Ninguna tarea de código termina antes de eso.
2. **El destino es literal.** "Llevalo a dev" no es main. "A prod pero sin release" no incluye el release. Si el destino es ambiguo, preguntá una vez al empezar, no al final. La tabla de destinos está en `ramas-y-releases`.
3. **Mergear necesita una orden explícita**, y vale solo para lo que se nombró.
4. **La fuente de verdad es el remoto.** Lo que cuenta es lo que está en `origin`, en el entorno de prueba y en producción, no tu copia.
5. **La CI se lee entera.** Esperá a que terminen todos los checks, leé cada resultado y reportá los obligatorios y los opcionales por separado.
6. **Verificá en el destino.** Después del merge o el deploy, abrí la URL real y confirmá que el cambio se ve. "El deploy terminó" no es lo mismo que "el cambio está".
7. **El turno no termina esperando.** Si falta una CI o un deploy, seguilo en segundo plano y hacé el paso siguiente. Si algo no depende de vos (un permiso, un secreto, una decisión), el último mensaje dice qué falta y quién lo tiene que hacer.
8. **Nada queda sin decir.** Si un paso no se hizo (un back merge pendiente, un check opcional en rojo, algo sin probar), va en el reporte.

## Trazabilidad

Si el proyecto usa tickets:

- **Cada pedido tiene un ticket.** Buscá primero si ya existe uno relacionado. Si no, crealo.
- **Un tema, un ticket.** No partas en tres algo que se resuelve junto.
- **El estado acompaña al PR**: "en progreso" al abrirlo y "hecho" al mergearlo.
- **"Hecho" quiere decir criterios verificados.** Antes de cerrar un ticket, probá cada criterio de aceptación en el entorno donde se puede ver, tildá en el cuerpo del ticket solo los que comprobaste y dejá un comentario con lo que hiciste y lo que viste. Lo que no pudiste verificar queda sin tildar, con el motivo. Que los tests pasen no prueba una pantalla.
- **Revisá que el PR cierre el ticket de verdad.** `Closes #N` solo cierra cuando el PR entra a la rama por defecto. Si la base es otra (por ejemplo `dev`), cerralo a mano después de publicar.
- **Lo que queda fuera de alcance** va a un ticket nuevo o al backlog, no a un comentario perdido en el chat.
- **Las decisiones y capturas finales** van al ticket o al PR, para poder retomar sin el chat.

## Reporte de entrega

Cerrá siempre con un bloque así, sin prosa alrededor:

```
Rama:     feat/xxx (desde origin/dev @ a1b2c3d)
PR:       https://github.com/org/repo/pull/123 (abierto | mergeado)
CI:       7/7 verde (opcionales: lint-docs ✓, e2e ✓)
Destino:  dev ✓ verificado en https://dev.example.com/ruta
Ticket:   ABC-123 → en progreso
Falta:    nada | back merge a dev (esperando CI)
```

Si algo no llegó, la línea lo dice. Nunca se omite.

## Errores típicos del agente

| Lo que hace | Por qué está mal | Qué hacer |
|---|---|---|
| Dice "listo" sin PR | La persona no lo puede ver | Commit, push y PR siempre |
| Mergea porque la CI está verde | Mergear es una decisión de la persona | Esperar una orden explícita |
| Lee el primer check verde | Los checks lentos (e2e, build) son los que fallan | Esperarlos todos y leerlos |
| "Deployado" sin mirar la URL | El build puede pasar y la página no cambiar | Abrir el destino y comprobar |
| Cierra con "espero a que termine la CI" | La persona tiene que preguntar "¿y?" | Seguir la CI y hacer el paso siguiente |
| Deja un monitor corriendo sin decir nada | Nadie sabe qué se está esperando | Decir qué esperás y cuánto suele tardar |
| Abre el PR y no mueve el ticket | El tablero miente | Cambiar el estado junto con el PR |
| Omite lo que no hizo | La persona lo descubre después | Línea "Falta" en el reporte |
| Cierra el ticket con un comentario y los criterios sin tildar | Nadie sabe si se cumplieron | Probar cada criterio, tildarlo y dejar la evidencia |
