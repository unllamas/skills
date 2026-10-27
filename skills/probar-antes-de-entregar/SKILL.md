---
name: probar-antes-de-entregar
description: QA funcional y visual que el agente hace sobre su propia UI antes de mostrarla. Tocar cada botón, usar cada control, descargar lo que se descarga, escanear lo que se escanea, medir en varios anchos, revisar light y dark, y confirmar que el preview que se comparte muestra la versión nueva. Usar antes de entregar cualquier pantalla, componente o flujo interactivo, y antes de pedir feedback visual. Para buscar los casos de datos extremos, combinar con una skill tipo break-ui.
---

# Probar antes de entregar

Esta skill hace UNA cosa: que la persona no sea la primera en encontrar que un botón no hace nada. No rediseña ni opina de estética. Usa lo que construiste como lo usaría alguien real, y reporta o arregla lo que no funciona.

## Postura

Cada bug funcional que encuentra la persona en su ronda de feedback es una ronda perdida. Ella vino a opinar del diseño y terminó haciendo QA. Si entregás una pantalla con un botón de descarga que no descarga, un QR que la cámara no lee o un buscador que se cuelga, el problema no es el bug sino que no lo probaste.

Probá como un usuario impaciente en el celular, no como el autor que sabe por dónde no hay que pasar.

## Reglas duras

1. **Cada control, una vez.** Cada botón, link, toggle, select, tab y campo de búsqueda se usa al menos una vez, y se anota qué pasó. Si un control no hace nada, se arregla o se saca.
2. **Cada salida, de punta a punta.** Lo que se descarga se descarga y se abre. Lo que se imprime se ve en la vista de impresión. Un QR se escanea con un lector real o con un decodificador. El link compartido abre donde tiene que abrir.
3. **Ningún control sobra.** Si hay dos botones que hacen lo mismo, o un control cuyo efecto el usuario nunca ve (un select que cambia algo en un PDF que no se muestra), es un defecto de diseño. Reportalo.
4. **Feedback en cada acción.** Si algo tarda, se ve que está cargando (skeleton o indicador). Navegar "en segundo plano" sin señal en pantalla es un bug.
5. **Anchos reales.** Medí en 320, 375, 768 y 1280 px como mínimo. En cada uno, comprobá que no hay scroll horizontal, que no se corta texto y que valores y fechas no se parten en dos líneas.
6. **Light y dark.** Las dos variantes, con captura de cada una.
7. **Estados raros.** Probá vacío, cargando, error, un solo elemento y muchísimos. Para datos extremos realistas, usá una skill de stress test.
8. **Coherencia de datos.** Lo que dice el resumen coincide con el detalle. No hay listas duplicadas, ni un "compite contra nadie" mientras la lista muestra otra cosa, ni un orden ilógico (por ejemplo "provisional" después de "definitivo").
9. **El preview es la versión nueva.** Antes de pasar un link, confirmá que el deploy terminó y que muestra el cambio. Si no, avisá.
10. **Medí, no mires.** Para afirmar "no hay scroll horizontal" o "no hay salto de layout", medilo: `scrollWidth > clientWidth`, posición del elemento antes y después de cargar. Que se vea bien en una captura no es lo mismo que comprobarlo.

## Cómo probar sin levantar todo

Si el entorno no permite levantar el proyecto completo (máquina chica o servicios pesados):

- Probá contra el preview desplegado de la rama.
- Usá un navegador headless para recorrer, clickear y medir.
- Si no hay forma de probar, decilo en la entrega: "No probé X porque Y". Nunca lo des por probado.

## Formato de reporte

```
Probado en: preview https://… (commit a1b2c3d), 320/375/768/1280, light+dark

✓ Buscar: filtra y muestra skeleton mientras carga
✓ Descargar PDF: descarga, abre y muestra los datos del formulario
✗ QR de la versión impresa: la cámara no lo lee (contraste bajo). Arreglado: QR negro sobre blanco, 4 módulos de margen
✗ "Copiar texto": duplica "Compartir". Propongo sacarlo
— Estado vacío: no hay forma de forzarlo en el preview, no probado
```

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Entrega una pantalla que solo vio en una captura | Recorrerla y usar cada control |
| "El botón de descarga está implementado" | Descargar el archivo y abrirlo |
| Genera un QR sin escanearlo | Decodificarlo y comprobar la URL |
| Prueba solo en desktop | Probar en 320, 375, 768 y 1280 |
| Prueba solo en light | Probar en los dos temas |
| Comparte un preview de un deploy anterior | Confirmar el commit del preview |
| Deja controles redundantes "por si acaso" | Uno por función |
