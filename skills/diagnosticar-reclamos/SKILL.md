---
name: diagnosticar-reclamos
description: Cómo investigar un reclamo de un cliente o usuario ("a X no le funciona Y", con captura o sin ella). Se lee producción en solo lectura, se confirma la ventana de tiempo, se excluyen cuentas internas y de demo, se ordenan hipótesis por probabilidad con evidencia y se separa workaround de arreglo. Cierra con un ticket y la ruta exacta en la UI. Usar ante cualquier ticket de soporte, captura de un cliente, "¿sabemos qué le pasa a…?" o "lo acaban de reportar".
---

# Diagnosticar reclamos

Esta skill hace UNA cosa: pasar de "un cliente dice que algo no anda" a "es esto, se ve acá, se resuelve así". No implementa el arreglo. Eso viene después, con `analizar-antes-de-codear` y `cerrar-el-ciclo`.

## Postura

Quien reporta está frustrado y quien te lo pasa necesita una respuesta para darle. Tu diagnóstico tiene que ser **verificable** (con evidencia), **ubicable** (dónde lo ve la persona) y **accionable** (qué hacer hoy y qué arreglar después).

El error más caro no es no encontrar la causa, sino afirmar una causa falsa con seguridad.

## Reglas duras

1. **Producción es de solo lectura.** Mirá, consultá y leé logs, pero no modifiques ni borres nada, ni "lo arreglo rápido en la base", sin una orden explícita. Si hay que tocar datos, proponé la operación exacta (qué filas y por qué) y esperá.
2. **Si te ordenan operar, el alcance es literal.** "Borrá las conversaciones y los contactos" no incluye nada más. Confirmá la cuenta y los ids antes de ejecutar.
3. **Confirmá la ventana.** Un reclamo de hoy se investiga con datos de las últimas horas o días, no de 90 días. El producto cambia, y lo viejo mezcla comportamientos.
4. **Excluí lo que no es real.** Cuentas internas, de demo, de QA y bots. Si una conclusión depende de una cuenta de demo, no es una conclusión.
5. **Hipótesis con evidencia.** Ordenadas por probabilidad, cada una con lo que la apoya (log, consulta, código), lo que la descartaría y cómo verificarla.
6. **Ruta en la UI.** Todo lo que el usuario o el equipo tenga que mirar o cambiar va con su ruta exacta y su link. Si decís que existe un campo, verificalo en el código.
7. **Separá workaround de arreglo.** "Hoy se destraba así, con la configuración actual" y "el arreglo real es este". Muchas veces el cliente necesita lo primero ya.
8. **Pedí la evidencia que falta.** Si la captura no alcanza, pedí lo concreto: la URL, la hora aproximada, el id de la conversación. No inventes el contexto.
9. **Si alguien ya dijo otra cosa, mostrá las dos.** Si un compañero dijo que estaba resuelto y vos ves lo contrario, decilo con la evidencia y no elijas en silencio.

## Flujo

1. **Leer el reclamo.** Qué cuenta es, qué esperaba, qué pasó y cuándo. Extraé de la captura todo lo que se pueda: texto, URL, hora.
2. **Ubicar la cuenta** en producción (solo lectura) y confirmar que es la correcta.
3. **Reproducir mentalmente** el flujo del usuario en el código: qué pantalla, qué endpoint, qué condición.
4. **Buscar la evidencia** en logs, eventos de analítica y estado en la base dentro de la ventana confirmada.
5. **Escribir el diagnóstico:**

```
Qué pasa: <una frase, en el idioma del cliente>
Por qué (probable): <causa> — evidencia: <log/consulta/línea>
Otras hipótesis: <B (menos probable, se descarta si…)>
Dónde se ve: <ruta en la UI + link>
Hoy se resuelve así: <workaround con la config actual>
Arreglo de fondo: <qué cambiar> → ¿abro ticket?
```

6. **Ticket.** Abrilo con el diagnóstico y la evidencia, asignado a quien corresponda, y enlazalo al reclamo original.
7. **Respuesta al cliente** (si te la piden): corta, sin jerga, con el paso que puede hacer hoy.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Analiza 30 o 90 días para un bug de ayer | Confirmar la ventana |
| Concluye con datos que incluyen cuentas de demo | Excluirlas o aclararlo |
| "Configurá el campo X" y el campo no existe en la UI | Verificar en el código y dar la ruta |
| "Lo arreglé en la base" sin orden | Proponer la operación y esperar |
| Una sola hipótesis dicha como hecho | Varias, ordenadas y con evidencia |
| Diagnóstico lleno de nombres de tablas | En palabras del cliente, y lo técnico aparte |
| Termina en el chat sin ticket | Ticket con evidencia y responsable |
