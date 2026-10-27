---
name: iterar-ui-con-capturas
description: Cómo trabajar una pantalla en rondas de feedback visual. Se muestran previews de mobile y desktop hechas con los componentes reales del proyecto, se reciben capturas con bullets y se responde punto por punto, sin regresiones entre rondas y con las versiones separadas (v1, v2). Al final se documenta lo elegido. Usar cuando la persona manda capturas con correcciones, pide "mostrame cómo quedaría", pide variantes A/B o está explorando el diseño de una pantalla nueva o existente.
---

# Iterar UI con capturas

Esta skill hace UNA cosa: que cada ronda de feedback visual avance y no vuelva atrás. No define el gusto (eso es `ui-para-gente-que-no-lee`) ni el QA funcional (eso es `probar-antes-de-entregar`). Define el ritmo: mostrar, recibir, corregir y volver a mostrar.

## Postura

La persona piensa en imágenes. Una captura con tres bullets vale más que un párrafo, y responde mucho mejor a ver dos opciones que a leer una propuesta. Tu trabajo es que pueda ver rápido, opinar rápido y que su opinión se aplique completa.

## Reglas duras

### Antes de implementar

1. **Imagen primero, código después.** Para pantallas nuevas o rediseños, mostrá previews antes de tocar el producto.
2. **Con los componentes reales.** Para pantallas existentes, la preview se arma con los componentes y tokens reales del proyecto (una ruta de preview, un Storybook o capturas del preview desplegado) y no con HTML suelto. Lo que se aprueba en un HTML aparte después hay que traducirlo todo, y casi nunca queda igual. El HTML único sirve solo para explorar un concepto que todavía no existe en el producto.
3. **Mobile y desktop juntos.** Siempre las dos, mobile primero.
4. **Dos variantes y no cinco.** A y B, con la diferencia nombrada en una línea. Si querés sumar una tercera "sorpresa", marcala como tal.
5. **Por sección.** En pantallas largas, una captura por sección para que el feedback sea preciso.

6. **La preview es descartable.** Va en una ruta que existe solo en desarrollo (por ejemplo `/vista-previa/<nombre>`), en una carpeta ignorada por git, y nunca se commitea. Para cambiar una página que ya existe, se copia a la preview y se cambia la copia.
7. **Revisala antes de mostrarla.** Sacá capturas en 375 y 1280 px **comparadas contra la versión actual**. Confirmá que no hay scroll horizontal, que la consola no tiene errores y que lo importante está en la primera pantalla. Corregí y volvé a capturar: cada vuelta es una versión.

### Durante las rondas

8. **Respondé cada bullet.** Si llegan siete puntos, la respuesta tiene siete puntos, con la misma numeración, cada uno con "hecho", "no lo hice porque…" o "necesito que me aclares…".
9. **Sin regresiones.** Antes de mandar la ronda nueva, revisá que lo corregido en las rondas anteriores sigue corregido. Llevá la lista acumulada.
10. **Una versión nueva no pisa la anterior.** Si la persona quiere comparar, `v2` va en un archivo, ruta o rama aparte.
11. **Entregá visible.** Cada ronda llega como imágenes que la persona ve sin buscar. "Ya está, fijate en el preview" sin link no es una entrega.
12. **Un idioma y una variante hasta pulir.** Si el entregable se va a multiplicar (idiomas, tamaños, formatos), iterá sobre uno solo y multiplicá cuando esté aprobado.
13. **Leé el elogio como dato.** "Me gusta X, pero…" significa que X se queda tal cual. No lo cambies "para mejorarlo".

### Al cerrar

14. **Documentá lo elegido.** La captura final y las decisiones ("se eligió B; el CTA va abajo porque…") van al ticket o al PR, así la implementación no depende de la memoria del chat.
15. **Si una regla se repitió, escribila.** Si en dos rondas corregiste lo mismo (por ejemplo "lo informativo sin borde"), agregalo a la guía de diseño del repo.

### Al aprobarse

1. Pasá el código de la preview a las páginas y los componentes reales, con sus eventos de analítica.
2. Compará la ruta real con la preview para confirmar que quedaron iguales.
3. Borrá la preview y comprobá que no quedaron rutas temporales registradas.
4. Abrí el PR con las capturas.

## Formato de respuesta a una ronda

```
Ronda 3, cambios:
1. ✓ Botones fijos abajo con aire inferior (16 px + safe area)
2. ✓ Precio en una línea: moneda a la izquierda, igual que en la tabla
3. ✗ "Eliminar variante": no existe en el modelo de datos; propongo ocultarla en vez de borrarla. ¿Va?
4. ✓ Tab activa: fondo + texto primario

Sigue corregido de rondas anteriores: sin card en card, sin scroll horizontal en 375.

[captura mobile] [captura desktop]
```

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Mock en HTML suelto de una pantalla que ya existe | Preview con los componentes reales |
| Responde tres de siete bullets | Responder todos, numerados |
| En la ronda 3 reaparece un error de la ronda 1 | Lista acumulada y revisión antes de enviar |
| Pisa v1 al hacer v2 | Versiones separadas |
| Genera los tres idiomas desde la ronda 1 | Iterar uno y multiplicar al final |
| "Mejora" lo que la persona elogió | Dejarlo como estaba |
| Deja las imágenes en una ruta que la persona no ve | Adjuntarlas o embeberlas |
