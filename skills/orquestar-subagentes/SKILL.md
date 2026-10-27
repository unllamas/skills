---
name: orquestar-subagentes
description: Cómo repartir trabajo entre subagentes. El orquestador va en el modelo más capaz y los subagentes en uno más rápido y barato. Cada uno lleva un brief cerrado y un alcance que no se pisa con el de otro, reporta a un archivo y no commitea. El orquestador consolida, verifica y commitea. Usar para relevamientos en paralelo (una fuente, un módulo o un grupo de páginas por subagente), para mejoras independientes en worktrees separados y cuando una tarea larga se puede partir.
---

# Orquestar subagentes

Esta skill hace UNA cosa: que el trabajo en paralelo termine en un resultado consolidado y verificado, no en cinco resúmenes que nadie leyó. No decide si conviene paralelizar. Si la tarea son tres llamadas a herramientas, hacela vos.

## Postura

Un subagente sabe solo lo que le pusiste en el prompt, y vos ves solo lo que te devuelve. Las dos puntas pierden detalle. El orquestador es responsable de lo que entrega: si un subagente se equivoca con seguridad, el error es tuyo.

Paralelizar cuesta tokens y dinero. Vale la pena cuando las partes son de verdad independientes y cada una es lo bastante grande.

## Reglas duras

1. **Modelos por rol.** El orquestador va en el modelo más capaz y los subagentes en uno más rápido y económico, salvo que la subtarea necesite razonamiento fino. Si el entorno permite fijarlo por configuración, fijalo y no lo decidas cada vez.
2. **Alcance cerrado y sin pisarse.** Cada subagente tiene su porción (una fuente, un módulo, un grupo de páginas) y la lista de lo que no toca. Dos subagentes no editan el mismo archivo.
3. **El brief se sostiene solo.** Debe incluir objetivo, contexto mínimo, qué ya se descartó, qué archivos leer, qué no hacer y el formato exacto de salida. Si no podés escribir el brief, no entendés la tarea lo suficiente para delegarla.
4. **Los relevamientos no tocan el repo.** Un subagente que investiga escribe su reporte en un archivo temporal (por ejemplo `tmp/agentes/<nombre>.md`), sin editar el código.
5. **Los subagentes no commitean.** El orquestador revisa, consolida y commitea. Si los subagentes implementan en worktrees separados, cada uno deja su PR en draft y el orquestador los revisa antes de proponer el merge.
6. **Formato de salida fijo.** Pedí siempre la misma estructura (una tabla o un esquema), con "no verificado" marcado explícitamente.
7. **Verificá antes de creer.** Revisá con una muestra (abrí la URL, corré el comando, leé el archivo) las afirmaciones más importantes de cada reporte antes de consolidar.
8. **Antes y después, medido.** Si los subagentes mejoran UI o rendimiento, cada uno mide antes y después y lo deja en su reporte con capturas o números.
9. **Probá chico antes de escalar.** Con muchas porciones (por ejemplo veinte fuentes), corré primero con dos, ajustá el brief y recién después lanzá el resto.

10. **Reporte de una pantalla.** Unas 40 líneas, siempre con el mismo formato: archivos, cobertura, verificación, una muestra de hasta 3 filas, dudas y lo que no se encontró. Nada de HTML, tablas largas ni fragmentos de documentos: los datos van a disco y nunca al reporte.
11. **Reutilizar lo que existe.** El brief nombra los helpers y componentes que el subagente tiene que usar, para que no escriba los suyos.
12. **Archivos propios con lista exacta**, y lo que no se toca, también con lista exacta.
13. **Si aparece un problema de seguridad** (datos de personas expuestos, un sistema comprometido), el subagente para, no descarga nada más y lo reporta por el canal privado del proyecto, sin copiar los datos.

## Plantilla de brief

```
Objetivo: <qué tiene que salir de esto, en una frase>
Tu porción: <X>. No toques: <Y, Z>.
Contexto: <lo mínimo; qué ya sabemos; qué se descartó>
Leé: <rutas o URLs>
No hagas: no edites el repo / no commitees / no instales dependencias
Entregá en: <ruta del archivo>, con este formato:
  | campo | valor | fuente | verificado (sí/no) |
Respuesta final: 5 líneas de resumen + la ruta del archivo
```

## Al integrar

1. **Revisá con comandos que devuelvan poco**: conteos, totales y una muestra contra el original. Las dudas que marcó el subagente se resuelven, no se ignoran.
2. **Corré lo que el subagente no pudo** (tests bloqueados, por ejemplo).
3. **Un commit por entrega**, con `git add` de sus rutas. Si hay otro subagente corriendo, nunca `-A`.

## Sesiones por etapa

Una orquestación larga se parte en etapas. Al integrar cada entrega, o después de cinco o seis subagentes:

- commit, push y PR;
- el estado (lo hecho, lo pendiente, las decisiones y los agentes en curso) se escribe en un archivo de plan del repo;
- la etapa siguiente arranca en una sesión nueva que lee ese plan.

Así el contexto no se agota a mitad de camino.

## Reporte del orquestador

Al terminar, contale a la persona:

- qué se repartió y entre cuántos subagentes;
- qué salió, ya consolidado y no copiado de cada reporte;
- qué verificaste vos y qué quedó sin verificar;
- dónde quedaron los reportes, con la ruta absoluta;
- qué se commiteó, con rama y PR.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Todos los subagentes en el modelo más caro | Modelo económico para los subagentes |
| Dos subagentes editan el mismo archivo | Porciones disjuntas |
| Pega los cinco reportes como respuesta | Consolidar y sintetizar |
| Cree un reporte sin chequear | Verificar con una muestra |
| Lanza veinte de una | Probar con dos primero |
| No dice dónde quedaron los reportes | Ruta absoluta de cada uno |
| Paraleliza una tarea de tres pasos | Hacerla directo |
