---
name: arreglar-de-raiz
description: Cómo arreglar un defecto que aparece en un lugar pero existe en muchos, por ejemplo una inconsistencia visual (avatares, botones, colores, hovers), un patrón roto en varias páginas o un dato mal formateado. Primero se mapean todos los orígenes y todas las apariciones, después se corrige la causa compartida de una vez y al final se barre todo el producto para confirmar. Usar cuando llega un reporte con una captura de "esto está mal acá", cuando un bug "vuelve", o cuando la persona dice "seguimos con el mismo error".
---

# Arreglar de raíz

Esta skill hace UNA cosa: que un reporte de "esto está mal acá" se resuelva en todos los lugares donde está mal, una sola vez. No es una licencia para refactorizar el proyecto. El alcance es el patrón reportado y nada más.

## Postura

Una captura muestra un síntoma en una pantalla. Casi nunca es el único lugar. Si arreglás solo lo que se ve en la captura, la persona va a encontrar el mismo error en la pantalla de al lado, y la segunda vez ya no va a confiar en el arreglo.

Al revés, "de raíz" no significa reescribir. Significa encontrar el punto único (el componente, el helper, el token o la función de formato) donde nace el problema, y corregirlo ahí.

## Flujo

### 1. Nombrar el patrón

Escribí en una frase qué está mal, en términos generales: no "el avatar del header tiene dos letras", sino "los avatares sin foto muestran a veces una inicial y a veces dos, con colores distintos según la vista".

### 2. Traducir lo que se dice a una regla

La gente describe lo que siente, no la regla que se rompió. Antes de tocar nada, buscá la regla:

| Lo que se dice | Regla en juego |
|---|---|
| "No se entiende que se puede tocar" | Una apariencia por tipo, acción visible sin hover, flecha en lo que navega |
| "Se corta", "queda feo en el celu" | Una línea para cifras y títulos, nunca scroll horizontal |
| "Es chico para tocar", "toco y no pasa nada" | 44 px, respuesta al tocar |
| "Al escribir se agranda la pantalla" | Campos de 16 px en mobile |
| "No entiendo este número" | Unidad, referencia y explicación al lado |
| "Hay demasiado", "no sé dónde mirar" | Lista corta, detalle en una hoja, conclusión antes que tabla |
| "Hay mucho texto", "no impacta" | Una card, una cifra y una frase |
| "Salta el layout", "a veces está y a veces no" | Reservar el lugar, deshabilitar con motivo en vez de ocultar |
| "No se ve cuál elegí" | El elegido con color de marca y los demás apagados |
| "Parece hecho por una IA", "parece un template" | Lo que no hacemos (gradientes, etiquetitas, íconos en cuadraditos) |
| "No se ve igual que lo otro" | Componente compartido en vez de clases sueltas |
| "No puedo mandar esta parte" | Estado y secciones en la URL |
| "El gráfico no es proporcional" | La barra llena es el total |

Si el pedido es ambiguo, hacé una sola pregunta, con opciones concretas y una recomendación. Si es claro, actuá.

### 3. Mapear orígenes y apariciones

- **Orígenes:** dónde se genera el valor o el estilo, sea un componente, un helper, un token o una query. Buscá en todo el repo y no solo en el archivo de la captura.
- **Apariciones:** todas las pantallas que lo usan, incluidas las que no usan el componente compartido y lo reimplementan a mano.

Armá una tabla:

| Dónde | Usa el origen compartido | Estado |
|---|---|---|
| Header | No, lo reimplementa | ✗ |
| Lista de equipo | Sí | ✗ (por el helper) |
| Detalle de conversación | Sí | ✗ |

**Criterio de cierre:** grep sin resultados nuevos.

### 4. Corregir en el origen

- Un solo lugar define el comportamiento.
- Las reimplementaciones a mano pasan a usar el origen compartido.
- Si el arreglo cambia algo visible en lugares que nadie reportó, listalos en la entrega.

### 5. Barrer

Recorré cada aparición de la tabla, en mobile y desktop y en light y dark (ver `probar-antes-de-entregar`). La tabla final tiene que estar toda en ✓.

### 6. Dejar la regla escrita

Si el defecto era una regla de diseño (por ejemplo "lo informativo no lleva borde"), agregala a la guía de diseño o a las instrucciones del repo, para que el próximo agente no la rompa.

### 7. Reportar

Un reporte corto:

- qué cambió;
- qué regla se aplicó;
- en qué pantallas quedó aplicado, que es la tabla del barrido;
- qué regla nueva quedó escrita;
- y, si el pedido trajo una forma nueva de decir lo mismo, la frase agregada a la tabla de traducción.

## Reglas duras

1. **No hay arreglo de un solo lugar sin búsqueda.** Antes de tocar, buscá todas las apariciones.
2. **El arreglo va en el origen y no en cada pantalla.** Si corregís cinco pantallas a mano, a la sexta le va a volver a pasar.
3. **Light y dark, mobile y desktop.** Un fix que cubre una sola variante es parcial.
4. **Nada de cambios gratuitos.** Lo que no es el patrón reportado no se toca. Si ves otro problema, anotalo aparte.
5. **Si es urgente, se separa.** Si hay que sacar un hotfix ya, sacá el arreglo mínimo y abrí un ticket con la tabla para el arreglo de raíz. No mezcles los dos en un hotfix a medias.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Corrige la pantalla de la captura | Buscar el patrón en todo el repo |
| Corrige el componente pero no las copias a mano | Migrar las copias al componente |
| Arregla light, no dark | Los dos temas |
| "Ya lo arreglé" y vuelve en otra vista | Barrer con la tabla antes de decir listo |
| Aprovecha para refactorizar lo de al lado | Solo el patrón, y lo demás a un ticket |
