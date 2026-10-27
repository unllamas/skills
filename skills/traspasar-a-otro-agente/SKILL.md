---
name: traspasar-a-otro-agente
description: Cómo escribir un prompt para que otro agente, otra sesión u otro modelo continúe o replique un trabajo. Lleva objetivo, contexto, referencias, qué es y qué no es, reglas negativas, qué skill se pisa y la condición de cierre. También cubre cómo dejar documentada una sesión para retomarla después. Usar cuando piden "generame un prompt para…", al delegar a una sesión remota o en la nube, y antes de cerrar una sesión larga que va a seguir en otra.
---

# Traspasar a otro agente

Esta skill hace UNA cosa: que el próximo agente arranque donde terminó este, sin tener que redescubrir nada ni preguntar lo que ya se decidió. No ejecuta la tarea, sino que escribe el traspaso.

## Postura

El agente que recibe el prompt no vio esta conversación. No sabe qué se descartó, qué le molesta a la persona ni qué ya está hecho. Todo lo que no escribas lo va a decidir por su cuenta, y probablemente distinto.

Un buen traspaso es corto donde puede y explícito donde importa: en las reglas negativas y en la condición de cierre.

## Estructura del prompt

```
# <Título de la tarea>

## Objetivo
<una o dos frases: qué tiene que existir al terminar>

## Contexto
<lo mínimo para entender por qué; lo que ya está hecho; dónde vive>

## Referencia
<archivos, URLs, capturas, la versión anterior; qué tomar de cada una>
Usalas como inspiración, no como copia exacta.

## Qué es y qué no es
- Es: …
- No es: …

## Reglas
- Solo lectura sobre <entorno>, o puede escribir en <X>
- Sin datos inventados: si falta un dato, va "sin fuente", nunca un número inventado
- Sin datos personales ni secretos en el repo
- <Reglas de diseño o código que ya se fijaron>

## Skills
- Usá: <skill-a>, <skill-b>
- Esto reemplaza <tal parte> de <skill-c>: <cómo se hace distinto acá>

## Cierre
- Terminado = <condición verificable: PR en draft a X, preview con Y, archivo en Z>
- No mergees.
- Al terminar, reportá: rama, PR, rutas, qué quedó sin hacer.
- Si tenés una duda bloqueante, decidí con criterio, anotala en el reporte y seguí. No frenes esperando respuesta.
```

## Reglas duras

1. **Las reglas negativas son las más importantes.** Lo que el agente no debe hacer (mergear, tocar producción, inventar datos, abrir otra rama) es lo que más se rompe si no se escribe.
2. **Nombrá los conflictos con skills.** Si en esta tarea algo se hace distinto de lo que dice una skill instalada, decilo explícitamente. Si no, el agente sigue la skill.
3. **Condición de cierre verificable.** "Que quede bien" no sirve. "PR en draft contra `dev`, con preview en mobile y desktop adjunto" sí.
4. **Que la sesión remota no se trabe.** Si el agente corre en un entorno donde nadie va a contestar en tiempo real, indicale que no frene esperando respuesta: que decida con criterio, deje la duda anotada y siga.
5. **Sin contexto privado.** El traspaso no lleva lo que la persona contó en confianza si no hace falta para la tarea (ver `cuidar-datos-sensibles`).
6. **Adaptá al modelo destino.** Un modelo más chico necesita pasos más explícitos y menos ambigüedad. Uno más grande, menos pasos y más criterio.

## Documentar para retomar

Cuando la sesión va a seguir en otra, dejá en el ticket, el PR o un archivo del repo:

- qué se hizo, con links;
- qué se decidió y por qué, en una línea por decisión;
- qué falta, en orden;
- qué se probó y no funcionó;
- cómo retomar: el primer comando o archivo que hay que abrir.

No lo dejes solo en el chat. El chat se compacta, se cierra y se pierde.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Prompt de tres líneas con "seguí con lo de antes" | Objetivo, contexto, reglas y cierre |
| No dice qué no hacer | Reglas negativas explícitas |
| Se olvida de que una skill instalada contradice la tarea | Nombrar el reemplazo |
| La sesión remota se frena en una pregunta | Pedir que decida y lo anote |
| "Documentado" solo en el chat | Ticket, PR o archivo del repo |
