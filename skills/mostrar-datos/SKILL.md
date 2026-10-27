---
name: mostrar-datos
description: Cómo presentar datos a personas no expertas. Mostrar la conclusión y no la tabla cruda, con unidades explícitas, orden por defecto con sentido, gráficos con escala honesta, el período actual primero, tiempos relativos, siglas reemplazadas por nombre, color o logo, y valores normalizados en vez de claves internas. Usar al construir tablas, listas, gráficos, dashboards, paneles de admin o cualquier pantalla que muestre números, y al revisar un análisis antes de mostrarlo.
---

# Mostrar datos

Esta skill hace UNA cosa: que un número signifique algo para quien lo mira. No es sobre cómo obtener los datos ni sobre el layout de la pantalla (eso es `ui-para-gente-que-no-lee`). Es sobre la distancia entre "el dato está" y "el dato se entiende".

## Postura

Los datos crudos son para quien ya sabe qué busca. La pantalla principal es para todos los demás, y tiene que mostrar el dato **cocinado**: la conclusión, el orden de magnitud, lo que cambió o lo que requiere atención. La tabla de 500 filas puede existir, pero en una página de "datos" o en una descarga, no como primera impresión.

Un gráfico que se puede leer mal se va a leer mal. Si sugiere una conclusión falsa (por ejemplo "se desfinanció" cuando solo cambió la escala), es peor que no mostrar nada.

## Reglas duras

### Qué mostrar

1. **Conclusión primero.** Arriba van uno a tres números o frases con impacto ("3 para atender, 1 para mirar, 6 bien"). Debajo, el detalle.
2. **Agrupá para bajar la carga.** Por prioridad, por estado o por categoría. Una lista larga sin agrupar obliga a leer todo.
3. **Período actual primero.** Siempre arranca por el año o mes en curso, aunque esté incompleto, aclarando hasta cuándo llegan los datos. Si no hay datos del período actual, decilo y explicá por qué.
4. **Histórico acotado.** Ocho períodos alcanzan para ver tendencia; con más, todo se diluye. El resto va detrás de un "ver más".
5. **Si no hay dato, se muestra que no hay.** Una celda con "sin dato" o un aviso, y nunca un número inventado, un cero falso ni un control que aparece y desaparece según el registro.

### Cómo mostrarlo

6. **Unidades siempre.** `$ 1,2 M`, `340 personas`, `12 %`. Un número sin unidad no se sabe si son miles o millones.
7. **Formato local.** Separador de miles, decimales y moneda del público. Los montos grandes van abreviados con la unidad.
8. **Orden por defecto con sentido.** Fechas de más reciente a más vieja y montos de mayor a menor. Nunca el orden de inserción de la base.
9. **Tiempos relativos para lo reciente.** "Hace 2 min" o "quedan 10 días", y no "2026-03-14T13:02Z" ni "vence el 22", que obligan a hacer la cuenta. La fecha exacta va en el tooltip.
10. **Nada de claves internas.** Ni `resp_area_tmp`, ni `settings.tabs.rules`, ni ids de base, ni enums en mayúsculas. Todo valor visible pasa por su etiqueta humana. Si ves una clave de traducción en pantalla, es un bug.
11. **Siglas resueltas.** Una sigla de dos letras no dice nada. Mostrá el nombre, o el logo o color propio de la entidad, o al menos un tooltip. Si no se conoce la entidad, va una variante "sin dato" y no se adivina.
12. **Normalizá antes de mostrar.** Nada de duplicados por mayúsculas o espacios, ni de nombres en MAYÚSCULAS crudas. Si la misma persona aparece dos veces, es un error de datos y no un detalle visual.
13. **Explicá lo raro.** Si un valor cae o salta por un motivo conocido (cambio de criterio, dato parcial), una nota corta al lado evita la conclusión equivocada.

### Gráficos

14. **La escala se entiende.** Si una barra está llena, se sabe qué es el 100%. Comparar barras con escalas distintas sin avisar es engañar.
15. **Colores distinguibles.** Si las categorías se ven todas del mismo tono, no sirve. El valor más fuerte va con el color más fuerte.
16. **Seleccionar es resaltar y apagar.** Al elegir un elemento, se pinta ese y se atenúa el resto. No alcanza con un borde fino.
17. **Gráfico para series y tabla para buscar.** Una serie temporal en tabla no se lee. Un dato puntual en gráfico tampoco.

18. **Partes de un total: la barra mide su porcentaje del total**, aunque se muestren solo las primeras. Si no, la más grande parece el 100%.
19. **Una card, una cifra y una frase.** La cifra grande y una oración corta, sin adjetivos. El matiz y los casos van en el detalle.
20. **Dos gráficos chicos seguidos van en dos columnas en desktop**, cada uno con su título. Si falta uno, el otro ocupa la fila.
21. **La ficha de una entidad va en dos columnas en desktop**: a la izquierda, fija, quién es y sus cifras, y a la derecha los gráficos y las listas. En mobile, una sola columna.
22. **Montos comparables entre años**: en moneda constante (ajustados por inflación), con la referencia visible ("en pesos de ago 2026").
23. **Las fuentes al final**, siempre en el mismo lugar: una fila por origen, con el link oficial y una copia archivada si la hay. Sin "Fuente:" repetido por toda la página.

### Análisis antes de mostrarlo

24. **Ventana correcta.** Si el producto cambia rápido, 90 días pueden mezclar realidades distintas. Confirmá la ventana con quien pregunta.
25. **Excluí lo que no es real.** Cuentas internas, de demo, de prueba y bots. Si no podés excluirlos, decí cuánto pesan en el resultado.
26. **Números concretos y no tablas abstractas.** Si te dicen "no entendí la tabla", respondé con frases del tipo "de 40 cuentas nuevas, 12 llegaron al paso 3".

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Tabla de 500 filas como vista principal | Resumen arriba y la tabla en una página de datos |
| `1234567` sin unidad | `$ 1,2 M` |
| Lista en orden de la base | Fecha o monto descendente |
| "Vence el 22" | "Quedan 3 días" |
| Muestra siglas como `AB` o `XY` sin explicar | Nombre, o logo o color de la entidad |
| Clave i18n visible en pantalla | Arreglar la traducción |
| Gráfico de barras con escalas por fila sin aviso | Escala común o escala explícita |
| Concluye incluyendo cuentas de demo | Excluir o aclarar |
| Histórico de 20 años en un gráfico | Últimos 8 y el resto en "ver más" |
