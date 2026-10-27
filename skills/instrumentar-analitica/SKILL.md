---
name: instrumentar-analitica
description: Cómo medir lo que se construye y cómo responder preguntas con analítica. Cada pantalla o acción nueva define sus eventos, que se nombran en inglés y se documentan en el idioma del equipo. Se excluyen las cuentas internas, se mide solo en producción y se trabaja con la ventana correcta. Toda respuesta termina en un número concreto y en un cambio posible. Usar al construir una feature, al armar dashboards o funnels, y al responder "¿cuántos…?", "¿por qué cayó…?" o "¿se usa esto?".
---

# Instrumentar analítica

Esta skill hace UNA cosa: que todo lo que se lanza se pueda medir y que toda pregunta de negocio se responda con un número confiable. Funciona con cualquier herramienta (PostHog, GA, la propia base). Las reglas son las mismas.

## Postura

Si no está medido, no se sabe si sirvió. La pregunta "¿tenemos trazabilidad de lo que hace el usuario acá?" tiene que tener respuesta antes del merge y no después.

Al revés, un número mal medido es peor que ninguno: si incluye cuentas de prueba, mezcla entornos o usa la ventana equivocada, lleva a decisiones equivocadas con apariencia de rigor.

## Reglas duras

### Al construir

1. **Cada feature define sus eventos en el mismo PR.** Qué acción importa, qué evento la registra y qué propiedades lleva.
2. **Eventos en inglés y documentación en el idioma del equipo.** Los nombres siguen `objeto_accion` en snake_case (`product_created`, `checkout_started`). Títulos de dashboards, descripciones e insights van en el idioma del equipo.
3. **Ids estables en los elementos.** Un atributo de tracking en los botones clave (`data-track="…"`) para no depender de textos que cambian.
4. **Medición declarativa.** Los clics importantes se miden con un atributo, sin JS: `data-track="area.element.action"` y las propiedades como `data-track-<nombre>`. El nombre de evento sigue el formato `área.elemento.acción`, en inglés y snake_case: `search.no_results`, `home.question.open`.
5. **Componentes que miden solos.** Hojas, buscadores, selectores, links externos y descargas registran su evento desde el componente compartido. No se repite en cada pantalla.
6. **Catálogo de eventos** en el repo, con la descripción de cada uno en el idioma del equipo (qué hizo la persona y qué propiedades lleva), sincronizado con la herramienta por script.
7. **Solo producción.** Staging y desarrollo no ensucian los datos, o van a un proyecto aparte.
8. **Las cuentas internas se excluyen** por filtro en la herramienta, no a mano en cada análisis.
9. **Sin datos personales en los eventos.** Ni mails, ni teléfonos, ni contenido de mensajes. Ver `cuidar-datos-sensibles`.
10. **Una fuente de verdad para la configuración.** Dashboards y funnels definidos en un script o archivo versionado, para recrearlos y que otra persona los entienda. No como clicks sueltos en la UI.
11. **Versionado con números.** Si un flujo cambia y hay que comparar versiones, la propiedad `version` es incremental (1, 2, 3) y no el id de un ticket.

### Al analizar

12. **Primero la pregunta.** Escribí en una frase qué se quiere saber y qué decisión depende de eso.
13. **Ventana correcta.** Confirmala con quien pregunta. Para un producto que cambia rápido, ventanas cortas (7 o 15 días) y comparables.
14. **Excluí lo que no es real**: cuentas internas, de demo, de prueba y bots. Si no se puede, decí cuánto pesan.
15. **No uses la base de producción para analítica** si existe una herramienta de analítica. No cargues la base con consultas pesadas.
16. **Respuesta en números concretos:** "De 40 cuentas nuevas en 7 días, 12 conectaron un canal (30%). El mayor abandono está en el paso 3". No tablas abstractas.
17. **Terminá en una acción:** qué cambiarías y qué evento lo mediría.
18. **Links directos.** Al dashboard, al insight o a la consulta, para que la persona lo abra.

### Decidir un cambio con los datos de uso

19. **Datos de al menos dos semanas**: vistas, clics, scroll, clics sin respuesta y búsquedas sin resultados. Sin contar las páginas en las que se estuvo trabajando.
20. **¿Posición o UX?** Si algo se usa poco y está debajo de donde baja la mayoría, es un problema de posición. Si está a la vista y nadie lo toca, es de UX. Respondé con las cifras.
21. **Un plan corto** con la métrica que va a mostrar si funcionó.
22. **Preview antes del código**, y después el PR.
23. **Medir después.** Anotá en la herramienta el día que se publica, y en el PR, qué métrica mirar y cuándo. Si no mejoró, se dice.

Con poco tráfico, una diferencia chica es una señal y no una conclusión.

### Privacidad y pruebas

- **Sin cookies ni grabación de sesiones** si no hacen falta. Así no se necesita banner.
- **Las búsquedas se pueden registrar**, recortadas (por ejemplo a 80 caracteres). Datos escritos en formularios, nunca.
- **Un proyecto de analítica por producto.** Si hay varios conectores configurados, usá el del proyecto y ningún otro.
- **En desarrollo no se envía nada.** Un flag de debug imprime los eventos en la consola.
- **Muchas herramientas descartan navegadores automatizados.** Para probar con un navegador headless contra producción, hace falta disimular `navigator.webdriver`.

### Accesos

24. **Usá el acceso que ya existe.** Si una sesión anterior configuró la integración, buscala antes de pedir una key nueva o de decir "no tengo acceso".
25. **Si no podés, pasos exactos.** Cada paso manual con su link directo a la pantalla de la herramienta, y verificá que la opción existe antes de mandarla a buscar.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Lanza la feature sin eventos | Eventos en el mismo PR |
| `Producto Creado` como nombre de evento | `product_created`, con título en español |
| Mide también en staging | Solo producción |
| Incluye cuentas internas en el funnel | Filtro global de exclusión |
| "No tengo acceso" cuando ya había integración | Buscar la configuración existente |
| Manda a buscar una opción que no está en la UI | Verificar antes y dar el link |
| Responde con una tabla de 30 filas | Tres números y una conclusión |
| Consulta pesada contra la base de producción | Usar la herramienta de analítica |
