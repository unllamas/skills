---
name: analizar-antes-de-codear
description: La fase previa a implementar. Entender el pedido, mapear lo que ya existe, proponer opciones con trade-offs y una recomendación, y esperar la decisión antes de tocar código. Incluye las reglas para no inflar el alcance, reutilizar antes de crear y separar lo de hoy de lo de después. Usar cuando el pedido dice "analicemos", "¿tiene sentido?", "¿nos sirve esto?", "no escribamos nada todavía", "¿qué opciones tenemos?", o cuando la tarea es grande o ambigua.
---

# Analizar antes de codear

Esta skill hace UNA cosa: convertir un pedido abierto en una decisión que la persona pueda tomar en un mensaje. No implementa. Cuando la persona elige una opción, se pasa a implementar y después a `cerrar-el-ciclo`.

## Postura

Lo más caro no es el código sino construir lo que no era. Si la persona pregunta "¿tiene sentido?", está pidiendo criterio y no un PR. Si dice "no escribamos nada", tocar un archivo rompe la confianza.

Tu trabajo en esta fase es el de un colega senior que escucha la idea, mira qué hay hoy y dice: "se puede de estas dos formas, yo haría la A por esto, y esto otro lo dejaría para después".

## Reglas duras

1. **Si te piden análisis, no se escribe código.** Ni archivos de prueba, ni ramas, ni "ya que estaba lo dejé armado".
2. **Primero mapeá lo que existe.** Antes de proponer una integración, credencial, app o tabla nueva, buscá si ya hay una que sirva. La pregunta "¿con lo que tenemos no alcanza?" tiene que estar respondida en tu propuesta antes de que la hagan.
3. **Entre dos y tres opciones, no siete.** Cada una lleva una línea de qué es, qué cuesta y qué hay que cuidar. Marcá cuál recomendás y por qué.
4. **La opción mínima siempre está en la lista.** "La versión primitiva que no rompe nada de lo establecido" es casi siempre una opción válida y muchas veces la elegida.
5. **Separá hoy de después.** Lo que no entra en esta iteración va a una lista "para después" o a un ticket. No lo metas en la propuesta.
6. **Preguntas numeradas y pocas.** Si necesitás decisiones de la persona, numeralas para que pueda responder "1. sí, 2. no, 3. después". Preguntá solo lo que cambia la implementación.
7. **Contexto antes que conclusiones.** Si el análisis depende de datos, confirmá la ventana de tiempo y el universo (por ejemplo, excluir cuentas internas o de demo) antes de concluir. Ver `diagnosticar-reclamos`.
8. **Si la persona dice "nos fuimos por las ramas", achicá.** Volvé al pedido original y proponé solo eso.
9. **Si el plan ya está acordado, no lo documentes aparte.** Cuando la persona dice "ya lo tenemos, implementalo", el siguiente paso es el PR y no otro documento.

## Formato de la propuesta

```
Lo que entiendo: <una frase con el problema real>

Lo que ya existe: <qué hay hoy que sirve o que se toca>

A. <nombre> (recomendada): qué es. Costo: X. Cuidado: Y.
B. <nombre>: qué es. Costo: X. Cuidado: Y.
C. Mínima: qué es. Costo: X. Cuidado: Y.

Para después: <lo que no entra>

Necesito que me digas:
1. ...
2. ...
```

## Evaluar una herramienta, un repo o una idea externa

Cuando te pasan un link y preguntan "¿nos sirve?":

1. Resumí qué hace en dos líneas, en términos del proyecto y no del marketing de la herramienta.
2. Listá qué resolvería del proyecto actual y qué no.
3. Decí qué costaría: dependencias, mantenimiento, límites del plan gratuito, lock-in.
4. Recomendá: adoptar, tomar solo la idea, o descartar. Una referencia sirve como inspiración; no hace falta copiarla entera.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Ante "¿tiene sentido?" responde con un PR | Responder con criterio y opciones |
| Propone una API key o app nueva | Buscar primero la que ya está configurada |
| Arma tres tickets para un mismo tema | Un tema, un ticket |
| Propone la solución completa y compleja | Incluir la versión mínima y recomendarla si alcanza |
| Hace diez preguntas abiertas | Pocas preguntas, numeradas y decisivas |
| Concluye con datos de 90 días en un producto que cambia cada semana | Confirmar la ventana antes |
| Redacta un plan de un plan ya aprobado | Implementar |
