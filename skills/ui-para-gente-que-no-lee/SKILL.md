---
name: ui-para-gente-que-no-lee
description: Reglas de criterio visual para interfaces que usan personas apuradas y no técnicas. Cubre qué es clickeable y qué es informativo, el color primario solo en acciones, nada de cards dentro de cards, cero saltos de layout, nada de scroll horizontal, valores en una sola línea, mobile first, targets táctiles, sheets, estados vacíos, light y dark. Usar al diseñar, construir o revisar cualquier pantalla o componente, y al recibir feedback visual. Para cómo mostrar tablas, números y gráficos, ver `mostrar-datos`. Para el texto, ver `escribir-copy`.
---

# UI para gente que no lee

Esta skill hace UNA cosa: que una persona que entra apurada, desde el celular y sin leer, entienda qué es cada cosa y qué puede tocar. No es sobre estética de marca ni animación, sino sobre legibilidad y affordance.

## Postura

El usuario no lee: escanea. Busca dónde tocar, y si dos cosas se ven iguales, asume que hacen lo mismo. Cada elemento que no se entiende sin hover, sin leer un párrafo o sin adivinar es un error de diseño, aunque "técnicamente esté".

Por defecto, menos es más. Antes de agregar un elemento, preguntate si alguien lo extrañaría si no estuviera.

## Reglas duras

### Qué se toca y qué no

1. **Lo interactivo se ve interactivo sin hover.** Botones, cards clickeables, inputs y selects llevan borde, fondo o forma de botón. Un ícono suelto sin contenedor no parece un botón.
2. **Lo informativo no se ve interactivo.** Si una card no hace nada al tocarla, no lleva el borde ni el hover de las que sí. Las dos variantes tienen que distinguirse a simple vista.
3. **Lo que navega lo anuncia.** Una flecha o un chevron en filas y cards que llevan a otra página.
4. **El hover acompaña y no revela.** Las acciones importantes se ven siempre, y el hover solo confirma. En mobile no existe el hover.
5. **El estado activo es inconfundible.** En tabs, filtros y navegación, la opción seleccionada no se distingue por un matiz sutil.

6. **Tres apariencias, y nada más.** Sobre el fondo de la página hay tres looks, y cada elemento cae en uno:
   - las **acciones** (botón secundario, de ícono, select) en un tono claro del color de marca con texto del color de marca;
   - **lo que se toca y lleva a otro lado** (cards, filas) en superficie con sombra o borde;
   - **lo informativo**, plano sobre el fondo y sin sombra.

   Lo elegido (tab activa, opción marcada) va en el color de marca, nunca blanco sobre blanco.
7. **Una sola forma por tipo.** Todos los controles con el mismo radio, todas las cards con el mismo radio y redondo solo en avatares y puntos. Una lista es un bloque con filas divididas, no una card por fila.
8. **Para elegir, el control según la cantidad:**
   - hasta 4 opciones cortas, un segmented control;
   - opciones largas o que abren formularios distintos, tiles que se acomodan en filas, sin scroll lateral;
   - muchas opciones, autocomplete en desktop y una hoja con buscador en mobile.
9. **Los filtros no cambian de forma.** Todos van juntos en una barra fija. Lo que no aplica se muestra deshabilitado con el motivo, y nunca desaparece.

### Color

10. **El color primario es para acciones y selección.** No va en íconos decorativos, títulos ni fondos de bloques informativos. Si todo tiene color, nada resalta.
11. **El color tiene significado.** Ámbar es advertencia, rojo es error o destructivo y verde es éxito. Cuando una entidad tiene su propio color (una marca, una categoría, un equipo), se usa ese y nunca uno arbitrario. Dos estados distintos no comparten color, y un mismo estado no cambia de color entre pantallas.
12. **El contraste pasa AA.** El texto secundario ("muted") es donde más se falla: medilo.
13. **Light y dark son dos entregas.** Todo ajuste visual se revisa en los dos temas. Arreglarlo en uno solo cuenta como arreglo parcial.

### Estructura

14. **Nada de cards dentro de cards.** Un solo nivel de contenedor. Si necesitás agrupar adentro, usá separadores, espacio o títulos.
15. **Un CTA principal por vista.** El resto es secundario o terciario.
16. **Cero saltos de layout.** Lo que carga reserva su lugar (skeleton del mismo tamaño). Los loaders no empujan contenido. Lo que no está disponible se muestra deshabilitado con su motivo, en lugar de desaparecer y mover todo.
17. **Sheets y paneles por encima.** Un detalle que se expande flota sobre el contenido y no lo corre. Al abrirlo, la página no vuelve arriba: se mantiene la posición de scroll.
18. **No se pierde el contexto.** Si hay scroll largo, lo que identifica la página (nombre, resumen) queda sticky. Navegar a un detalle relacionado no te saca del flujo en que estabas.
19. **Densidad con criterio.** No repitas el título en breadcrumb, header y subtítulo. Las acciones secundarias van como ícono con tooltip. En desktop, dos columnas en vez de un bloque estirado al 100%.

20. **La acción de la página va en el encabezado.** Compartir, editar o exportar van a la derecha del título, como ícono con tooltip, y nunca en una fila propia.
21. **El link para atrás va pegado al encabezado**, en una sola línea arriba del título. La ruta termina en la página actual y no se repite el título en un subtítulo.

### Mobile

22. **Mobile first.** Se diseña la columna primero y se expande a filas en desktop, no al revés.
23. **Nunca scroll horizontal en la página.** Revisalo en 320 y 375 px. Solo pueden scrollear en horizontal las filas explícitamente scrolleables, como chips o tabs.
24. **Targets de al menos 44×44 px.** Los botones de solo ícono son cuadrados.
25. **Valores, títulos cortos y fechas en una línea.** Si un monto o una fecha salta a dos líneas, el layout está mal: truncá con ellipsis, achicá o reubicá.
26. **Aire inferior.** Botones fijos abajo con espacio sobre el borde y la safe area. Nada pegado al borde de la pantalla.
27. **El menú mobile se abre, se cierra y no genera doble scroll.** Probalo con la página scrolleada a la mitad.

### Formularios

28. **Campos de 16 px en mobile.** Con menos, iOS agranda la página al enfocar. Nunca bloquees el zoom.
29. **El teclado correcto** con `type`, `inputMode` y `enterKeyHint`, y una respuesta visible al tocar (`active:`).
30. **El botón principal de un formulario nunca está deshabilitado por datos que faltan.** Un botón gris que no hace nada no explica qué falta, y la persona no sabe qué hacer. El botón se puede tocar siempre. Al tocarlo se valida, el campo con error se pinta (borde y foco en rojo) y debajo dice lo que hay que poner ("Poné un teléfono o un email. Con uno alcanza."), y el foco va al primer campo con error. La línea del mensaje está reservada siempre, vacía o con una ayuda, para que el error no empuje el formulario. Los errores aparecen después del primer intento, nunca mientras la persona escribe por primera vez. Solo se deshabilita mientras se envía, para no mandar dos veces, y con el texto de lo que está pasando ("Guardando…").

### Accesibilidad y movimiento

- **Elementos nativos.** `<button>` para acciones y `<a>` para navegar, nunca `<div onClick>`. El foco siempre visible, Escape cierra y todo se puede hacer con teclado.
- **Nombre accesible** en todo lo que se toca. El color nunca es la única señal. Contraste de 4,5:1 en texto.
- **Movimiento mínimo.** 200 ms o menos, `motion-safe:` para desplazamientos y escalas, propiedades con nombre (nunca `transition-all`), y el movimiento nunca es la única señal.

### Estados

31. **Un solo estado de "trabajando".** No muestres dos spinners distintos para lo mismo, ni un "listo" que a nadie le importa.
32. **El vacío se explica.** "No hay datos para este período" junto con la acción posible, y nunca una tabla vacía muda.
33. **No le digas al usuario lo obvio.** No le muestres en qué dispositivo está ni le expliques la UI con texto cuando la UI se puede explicar sola.
34. **Lo que se comparte vive en la URL.** La tab, el filtro o la sección abierta que alguien querría mandar por chat quedan en la URL. Cada título de sección largo tiene su ancla.

## Lo que no hacemos

Cards dentro de cards, etiquetitas sobre los títulos, secciones numeradas, gradientes y brillos, íconos en cuadraditos de colores, botones genéricos ("Saber más") y títulos vagos. Parecen plantilla y le quitan seriedad al contenido.

## Checklist rápido

Antes de entregar una pantalla, comprobá cada punto:

- [ ] Lo clickeable y lo informativo se distinguen sin hover.
- [ ] El color primario solo está en acciones y selección.
- [ ] No hay card dentro de card.
- [ ] No hay saltos de layout al cargar, filtrar o abrir.
- [ ] No hay scroll horizontal en 320, 375 ni 768 px.
- [ ] Valores y fechas ocupan una sola línea.
- [ ] Los targets miden 44 px o más.
- [ ] Está revisado en light y en dark.
- [ ] El estado vacío y el de carga están diseñados.
- [ ] El estado compartible está en la URL.
- [ ] Ningún botón principal está deshabilitado por datos que faltan: al tocarlo, explica qué falta.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Botón de cerrar como ícono suelto | Contenedor cuadrado de 44 px con borde o fondo |
| Cards informativas y clickeables idénticas | Borde y hover solo en las clickeables |
| Íconos de color primario como decoración | Íconos neutros, y el primario solo en CTAs |
| Panel lateral que corre el contenido | Sheet por encima |
| Abrir un sheet resetea el scroll | Conservar la posición |
| Ajuste solo en light mode | Revisar y ajustar también dark |
| Opción que desaparece si no hay datos | Opción deshabilitada con motivo |
| Botón "Guardar" gris hasta que el formulario está completo | Botón activo que al tocarlo marca qué falta, campo por campo |
| Card con card adentro con card adentro | Un nivel de contenedor y separadores |
