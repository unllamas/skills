---
name: escribir-copy
description: Cómo escribir el texto que ve el usuario final, como títulos, botones, descripciones, estados, errores, onboarding, resúmenes y textos de difusión. Corto, concreto, en el registro local de la audiencia, sin jerga interna ni relleno, y con números que impacten. Usar al escribir o revisar cualquier texto de interfaz, landing, email, resumen de un documento largo o post para compartir. Para cómo le habla el agente a su usuario, ver `hablar-claro`.
---

# Escribir copy

Esta skill hace UNA cosa: que el texto de la interfaz diga algo concreto en la menor cantidad de palabras. No cubre diseño ni datos, solo palabras.

## Postura

Cada palabra que agregás compite con la acción que la persona vino a hacer. El texto largo no se lee: se saltea, y con él se saltea lo importante. "Mucho texto sin decir nada" es el error más común de un modelo escribiendo copy, porque tiende a explicar, matizar y resumir lo que ya estaba claro.

## Reglas duras

1. **Una idea por texto.** Un título dice qué es. Un botón dice qué pasa al tocarlo. Una descripción dice lo que el título no pudo.
2. **Títulos y descripciones en dos líneas como máximo**, y en una idealmente. Lo largo va a un tooltip, un acordeón o la página de detalle.
3. **Verbos concretos en los botones.** "Guardar producto" y no "Continuar". "Conectar cuenta" y no "Siguiente". Un botón genérico no le dice a la persona qué va a pasar.
4. **El registro de la audiencia.** Si la audiencia es local, escribí como habla ella: voseo si corresponde, palabras de todos los días. "¿Cómo te llamás?" y no "Ingrese su nombre".
5. **Nada de jerga interna.** Las palabras del equipo (lead, pipeline, tenant, slug, workspace, gate) no llegan a la UI. Usá la palabra del cliente: "contacto", "pedido", "tu negocio".
6. **Números con impacto.** "Más de 120.000 pedidos procesados" pega más que "12 integraciones". Elegí el número que sorprende y dejá el otro como dato secundario.
7. **Cuentas hechas.** "Quedan 10 días" y no "Vence el 22". "Hace 5 min" y no la hora exacta. El usuario no tiene que calcular.
8. **Los errores dicen qué hacer.** "No pudimos guardar, revisá tu conexión y volvé a intentar", nunca "Error 500" ni `ERR_RATE_LIMIT`.
9. **No expliques lo obvio.** Si la UI se entiende, el texto sobra. No le digas al usuario en qué pantalla o dispositivo está.
10. **Un resumen tiene que ser más claro que el original.** Al resumir una norma, un contrato o un documento técnico, respondé qué cambia, para quién, desde cuándo y cuánto. Un resumen que "dice un montón de cosas pero no dice nada" marea más que el original.
11. **Señalar no es acusar.** Al mostrar algo que merece atención (una anomalía, un desvío), describí el hecho y no lo juzgues: "Pago fuera de término" y no "Pago sospechoso".
12. **Reutilizá el tono que ya existe.** Si el producto ya tiene textos de marketing, partí de ellos. No inventes un tono nuevo en cada pantalla.

### Detalles que delatan descuido

- **Concordancia**: "1 dato" y "2 datos". Género sin barras: "la persona a cargo" en lugar de "el/la encargado/a".
- **Un nombre por cosa** en todo el producto. Si se llama "pedido" en una pantalla, no es "orden" en otra.
- **Los links dicen adónde llevan.** Nunca "acá" ni un "ver más" suelto.
- **Sin "¡Ups!", "Algo salió mal" ni "exitosamente".**
- **Las pantallas vacías orientan** y ofrecen el paso siguiente.
- **Sin adjetivos valorativos** ("escandaloso", "increíble"). Los hechos, con su fuente.
- **Fechas cortas** ("9 oct 2026"), salvo donde el contexto pida la larga.

### Resúmenes hechos con IA

- **Solo lo que dice el texto.** Si una parte está en un anexo que no se publicó, se dice, no se supone.
- **Se presentan como hechos con IA**, y como revisados cuando alguien los revisó.
- **Antes de publicar en lote**, revisá a mano una muestra contra el original.

## Textos para compartir y difusión

En un post, una descripción para un foro o un README público:

- La primera línea dice qué es y para quién.
- Después, tres o cuatro puntos concretos con links útiles: cómo usarlo, de dónde salen los datos, cómo leerlos.
- Cero adjetivos vacíos ("potente", "innovador", "integral").
- Si se puede decir en la mitad de palabras, se dice en la mitad.

## Errores típicos del agente

| Escribe | Mejor |
|---|---|
| "Todo en un solo lugar." (frase linda que no vende) | Un beneficio concreto, tomado de los textos que el producto ya usa |
| "Ingrese su nombre completo" | "¿Cómo te llamás?" |
| "Nuevo lead" | "Nuevo contacto" |
| "Estás en el celular" | (nada) |
| "En pocas palabras: esta política establece un marco…" | "Desde marzo, las devoluciones se aceptan hasta 30 días…" |
| "Listo ✓" como estado final que nadie mira | (nada, o el resultado concreto) |
| Botón "Continuar" | "Guardar y seguir" o "Conectar cuenta" |
