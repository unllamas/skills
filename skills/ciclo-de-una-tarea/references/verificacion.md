# Verificación

Cómo se comprueba que el cambio funciona, no rompe nada y cumple el issue, y cómo se reporta lo que se verificó. Corresponde a la etapa 7 del ciclo.

## La regla

Un check pasó solo si se ejecutó en esta tarea, sobre el estado final del cambio, terminó bien y leíste su salida. Todo lo demás se reporta como lo que es: falló, no se pudo correr o no se corrió.

"Debería pasar", "pasaba antes", "es un cambio chico" y "la CI lo va a correr" no son verificaciones.

## 1. Descubrir los checks del proyecto

Esta skill no impone comandos, lenguajes, frameworks ni gestores de paquetes. Cada proyecto tiene los suyos. Buscalos en este orden:

1. `verification.commands` en `.ciclo-de-una-tarea.yml`, si existe.
2. Las instrucciones del repo: `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md` o `README`.
3. La definición de la CI: los pasos que corre en cada PR son los que importan.
4. Los scripts y tareas del proyecto: el manifiesto del gestor de paquetes, un `Makefile`, un task runner o una carpeta de scripts.
5. La configuración de las herramientas, que indica cuáles existen aunque no tengan un script.

Si no encontrás cómo correr algo importante, preguntá. No inventes un comando y lo presentes como "el del proyecto".

## 2. Qué verificar

Corré lo que corresponda al cambio. No todo proyecto tiene todos estos checks, y no todo cambio los necesita a todos.

| Check | Qué comprueba | Cómo correrlo |
|---|---|---|
| **Tests unitarios** | Que la lógica cambiada se comporta como se espera | Primero los del área tocada. Después la suite completa, si es razonable |
| **Tests de integración** | Que las partes siguen funcionando juntas | Si el cambio cruza módulos, servicios o la base de datos |
| **Lint y formato** | Que el código cumple las reglas del repo | En modo verificación, sobre lo que cambiaste. No reformatees el repo entero |
| **Tipos** | Que no hay errores de tipado | Si el proyecto tiene tipado estático o anotaciones verificadas |
| **Build** | Que el proyecto compila o empaqueta | Si el cambio puede afectar el build: configuración, dependencias, imports |
| **Prueba en ejecución** | Que el cambio funciona usándolo | Correr la aplicación, el comando o el endpoint y ver el resultado real |
| **Regresión** | Que lo que funcionaba sigue funcionando | Repetir la reproducción del bug original y probar lo que está alrededor |

En un bug, la verificación central es que el problema reproducido en la etapa de análisis ([implementacion.md](implementacion.md), sección 1) ya no ocurre.

## 3. Criterios de aceptación

Cada criterio del issue se verifica por separado, con evidencia: el test que lo cubre, el comando y su salida, o lo que se vio al usarlo. Un criterio que no se pudo comprobar queda marcado como pendiente, con el motivo. Que pasen los tests no prueba un criterio que los tests no cubren.

## 4. Revisar el diff final

Antes de entregar, leé el diff completo contra la base:

```sh
git diff <remoto>/<base>...HEAD
```

Buscá:

- Archivos o cambios que no son de la tarea.
- Código de depuración, comentarios temporales o `TODO` sin issue.
- Secretos, credenciales, rutas locales o datos personales.
- Cambios en el lockfile sin una dependencia nueva.
- Tests desactivados, saltados o debilitados.
- Documentación que quedó desactualizada por el cambio.

## 5. Cuando algo falla

- **Falla por tu cambio:** arreglalo y volvé a correr el check. No lo silencies, no lo saltees y no ajustes el test para que pase.
- **Ya fallaba antes:** confirmalo corriendo el mismo check sobre la base, si es posible. Reportalo aparte como preexistente. No lo arregles en esta rama salvo que esté en el alcance; proponelo como issue de seguimiento.
- **Falla a veces (flaky):** corrélo de nuevo para confirmarlo y reportalo como inestable, con lo que viste. No lo declares aprobado por la corrida que salió bien.

## 6. Checks que no se pueden correr

A veces un check no se puede ejecutar: el proyecto no tiene tests, falta una credencial o un servicio externo, tarda demasiado o requiere un entorno que no existe en la máquina. En ese caso:

1. Decí cuál no corrió y por qué, con la causa concreta.
2. Decí qué hiciste en su lugar, si hiciste algo (un test más chico, una prueba manual, una lectura del código).
3. Decí qué tendría que hacer una persona para correrlo.

Nunca lo pongas en la lista de lo aprobado.

## 7. La CI después del push

La CI del PR es una verificación más, no un reemplazo de la local. Esperá a que terminen todos los checks y leé cada resultado. Separá los obligatorios de los opcionales. Mientras sigan corriendo, decí que están en curso, no que están en verde.

## 8. Cómo reportarlo

Reportá la verificación en la conversación y en el PR con una tabla así:

| Check | Comando o método | Resultado | Notas |
|---|---|---|---|
| Tests unitarios | `<comando del proyecto>` | ✅ Pasó | 48 tests |
| Lint | `<comando del proyecto>` | ❌ Falló | 2 errores preexistentes en archivos que no se tocaron |
| Build | — | ⚠️ No se corrió | Necesita una credencial que no está disponible |
| Prueba en ejecución | Reproducción del bug | ✅ Pasó | El caso del issue ya no falla |
| Criterio 1 del issue | Test nuevo | ✅ Pasó | |
| Criterio 2 del issue | — | ⚠️ Pendiente | Requiere el entorno de prueba |

Los estados posibles son: ✅ pasó, ❌ falló, ⚠️ no se pudo correr o quedó pendiente, y "no aplica", con el motivo.
