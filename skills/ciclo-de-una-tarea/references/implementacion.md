# Implementación

Cómo se pasa de un issue entendido a un cambio hecho: analizar, encontrar la causa raíz, poner límites, planificar y construir de a poco. Corresponde a las etapas 3, 4 y 6 del ciclo.

## 1. Analizar el problema

Antes de pensar en la solución, escribí en una o dos oraciones qué problema hay. Si no podés, todavía no lo entendés.

- **Bug:** reproducilo antes de tocar código. Anotá los pasos, la entrada, lo que pasa y lo que debería pasar. Si no se puede reproducir, decilo y pedí más datos antes de "arreglar" a ciegas.
- **Funcionalidad:** entendé el resultado que busca quien la usa, no solo la lista de cambios. Los criterios de aceptación son el contrato.
- **Mantenimiento o refactor:** definí qué tiene que seguir funcionando igual y cómo lo vas a comprobar.

## 2. Encontrar la causa raíz

El síntoma es donde se ve el problema. La causa es donde nace. Se arregla la causa.

1. Seguí el camino desde el síntoma hacia atrás: qué dato, qué función o qué decisión produce el resultado equivocado.
2. Preguntá "¿por qué?" hasta encontrar la regla o el supuesto que se rompe.
3. Buscá en el resto del código el mismo defecto o el mismo patrón roto. Si la causa es una sola, el arreglo en el origen cubre todos los casos.
4. Si el arreglo en el origen es mucho más grande o más riesgoso que el issue, frená y presentá las opciones (arreglo de fondo o paliativo) con su costo. Un paliativo solo se aplica si la persona lo elige, y queda escrito como tal en el PR, con un issue de seguimiento propuesto.

No silencies errores, no agregues condiciones especiales para el caso que falla y no desactives validaciones para que el síntoma desaparezca.

## 3. Descubrir las convenciones del repo

Leé antes de escribir, en este orden:

1. Las instrucciones para agentes y personas: `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `README` y documentación de arquitectura o procesos.
2. `.ciclo-de-una-tarea.yml`, si existe.
3. La configuración de herramientas: formateadores, linters, tipado, tests y build. Dicen qué estilo se exige.
4. La CI: muestra qué checks importan de verdad y cómo se corren.
5. El código vecino: cómo se nombran las cosas, cómo se estructuran los módulos, cómo se manejan los errores y cómo son los tests.
6. El historial reciente: cómo son los commits y los PRs que se aceptaron.

Identificá el lenguaje, el gestor de paquetes, el sistema de build y los comandos de verificación del proyecto. No los asumas por costumbre. Si conviven varios (por ejemplo, dos gestores de paquetes), usá el que indiquen los lockfiles y la documentación.

## 4. Límites del alcance

- **Entra:** lo necesario para cumplir los criterios de aceptación, incluidos los tests y la documentación que ese cambio requiere.
- **No entra:** refactors que no hacen falta, renombres, cambios de formato en archivos que no tocás, actualizaciones de dependencias, "mejoras de paso".
- **Zona gris:** si para arreglar la causa raíz hay que tocar algo que el issue no menciona, explicalo en el plan y seguí solo si es parte natural del arreglo. Si cambia el alcance, aplicá [gestion-de-tareas.md](gestion-de-tareas.md), sección 6.

## 5. Planificar en proporción

El plan tiene el tamaño de la tarea. Usá la [plantilla de plan](../plantillas/plan-de-implementacion.md) cuando suma, no siempre.

| Tamaño | Ejemplos | Plan |
|---|---|---|
| Trivial | Un typo, un texto, un valor de configuración evidente | Una oración en la conversación |
| Normal | Un bug acotado, una funcionalidad chica en un módulo | Plan corto: problema, enfoque, archivos y cómo se verifica |
| Complejo o de alto riesgo | Ver la lista de abajo | Plantilla completa, **presentada y confirmada antes de implementar** |

Es de alto riesgo si:

- Cambia datos guardados, el esquema de una base de datos o el formato de algo persistido.
- Cambia un contrato público: una API, un formato de archivo, un comando o un evento que consumen otros.
- Toca autenticación, autorización, pagos, permisos o manejo de datos personales.
- Borra datos o es difícil de revertir.
- Suma una dependencia nueva o cambia la versión de una existente.
- Abarca muchos módulos o cambia la arquitectura.

## 6. Dependencias

- Antes de sumar una dependencia, buscá si el proyecto ya resuelve eso con algo que tiene: una utilidad interna, la biblioteca estándar o una dependencia que ya usa.
- Una dependencia nueva necesita una razón y la confirmación de la persona. En el PR se dice cuál es, por qué y qué alternativa se descartó.
- Instalá con el gestor del proyecto, para que el lockfile se actualice de forma consistente. No mezcles gestores.
- No actualices dependencias que no tienen que ver con la tarea.

## 7. Desarrollo incremental

- **Pasos chicos.** Cada paso cambia una cosa, se verifica y, si queda estable, se commitea ([flujo-de-git.md](flujo-de-git.md), sección 8).
- **Si se puede, test primero.** En un bug, un test que falla reproduciendo el problema y que pasa con el arreglo es la mejor evidencia.
- **Los tests no se adaptan a la implementación.** Un test existente solo se cambia si el comportamiento esperado cambió según el issue, y se explica en el PR. Si un test parece estar mal, decilo y no lo "arregles" en silencio.
- **Sin código muerto ni temporal.** Nada de logs de depuración, código comentado o `TODO` sin issue en el commit final.
- **Sincronizá con la base** cuando corresponde ([flujo-de-git.md](flujo-de-git.md), sección 6).
- **Si el plan no funciona,** no improvises un camino distinto en silencio. Si el desvío es menor, anotalo para el PR. Si cambia el enfoque, el riesgo o el alcance, avisá antes de seguir.

## 8. Hallazgos fuera de alcance

Lo que encuentres y no sea parte del issue se anota y no se arregla en esta rama. Al final se propone como issue de seguimiento, con autorización ([gestion-de-tareas.md](gestion-de-tareas.md), sección 9).

## 9. Cuándo pedir confirmación

Frená y preguntá antes de seguir cuando:

- El issue tiene una ambigüedad material ([gestion-de-tareas.md](gestion-de-tareas.md), sección 5).
- La tarea es compleja o de alto riesgo (sección 5).
- La causa raíz lleva a un cambio mucho más grande que el issue.
- Hace falta una dependencia nueva.
- El cambio rompe compatibilidad o exige una migración.
- Hay que borrar código, datos o archivos que no creaste.
- Necesitás credenciales, secretos, accesos o servicios que no tenés.
- Hay dos caminos razonables con consecuencias distintas para quien usa el producto.

Preguntá una vez, con contexto, las opciones y tu recomendación. Mientras esperás, avanzá con lo que no depende de la respuesta.
