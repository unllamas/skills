# Skills

Skills para agentes de código (Claude Code, Codex, Cursor y cualquier agente que lea `SKILL.md`), en español.

Salen de cientos de sesiones de trabajo real con agentes. Cada una junta las mismas correcciones que hubo que repetir una y otra vez: trabajo que quedaba a medias, explicaciones en jerga, pantallas entregadas sin probar, datos mostrados en crudo y arreglos que solo tapaban el síntoma.

Cada skill hace **una sola cosa** y tiene el mismo esqueleto: **Postura**, **Reglas duras** y **Errores típicos del agente**, siempre y en ese orden. Entre las reglas y los errores puede haber un **Flujo**, un **Formato** u otras secciones propias. Los errores típicos son una tabla con lo que hace el agente y lo que hay que hacer en su lugar.

## Instalar

```bash
npx skills@latest add unllamas/skills
```

O copiá la carpeta de la skill que quieras a `~/.claude/skills/` (global) o a `.claude/skills/` (por proyecto).

## Estructura del repo

Las skills viven en un solo lugar, `skills/`. Cada agente las encuentra por un symlink, así que no hay copias que se desincronicen:

```
skills/            ← la única copia
.agents/skills  →  ../skills   (Codex y los agentes que leen .agents/)
.claude/skills  →  ../skills   (Claude Code)
AGENTS.md          ← las instrucciones del repo, para todos los agentes
CLAUDE.md          ← solo @AGENTS.md
CHANGELOG.md       ← qué cambió, día por día
```

Para sumar otro agente, se agrega un symlink a `skills/`. Las reglas para escribir una skill están en [AGENTS.md](./AGENTS.md).

## Referencia

### Git y entregas

- **[ciclo-de-una-tarea](./skills/ciclo-de-una-tarea/SKILL.md)**: el ciclo completo de una tarea, del issue al PR. Issue primero (si no existe, el agente lo crea), trabajo aislado, causa raíz, verificación sin inventar resultados y PR vinculado. El merge y el despliegue los decide una persona. Sirve para cualquier stack y se configura con un `.ciclo-de-una-tarea.yml` opcional. Más abajo está [el detalle](#ciclo-de-una-tarea).
- **[ramas-y-releases](./skills/ramas-y-releases/SKILL.md)**: flujo `dev`/`main`. Rama por tarea con squash a `dev`, publicación con merge commit, hotfix desde `main` con back merge y Conventional Commits. El agente no mergea sin pedido explícito. Incluye la plantilla de PR y el workflow de back merge.
- **[releases-y-changelog](./skills/releases-y-changelog/SKILL.md)**: un release de GitHub por día, armado por un workflow, y un `CHANGELOG.md` a mano para quien usa el producto. Incluye el workflow del release diario y la plantilla del changelog.
- **[escribir-commits](./skills/escribir-commits/SKILL.md)**: commits y títulos de PR con la estructura de Conventional Commits 1.0.0, todo en inglés salvo la descripción, y qué hace cada tipo en un release. Incluye cómo filtrar el historial por tipo, el workflow que valida el título, el que etiqueta cada PR por tipo y la configuración para que las notas de GitHub salgan agrupadas, y el cálculo de la versión.
- **[cerrar-el-ciclo](./skills/cerrar-el-ciclo/SKILL.md)**: define "terminado". El cambio llega al destino pedido y se verifica ahí, con la CI leída entera, el ticket al día y un reporte de entrega.
- **[escribir-issues](./skills/escribir-issues/SKILL.md)**: issues que se entienden de un vistazo. Tipo nativo (Bug, Feature, Task), labels `area:`, título `Sección: qué cambia` y cuerpo con problema, propuesta y criterios de aceptación.
- **[convenciones-de-codigo](./skills/convenciones-de-codigo/SKILL.md)**: idioma, dónde va cada archivo, reutilizar antes de crear, no silenciar reglas, el costo de cada servicio nuevo y commits limpios.

### Cómo se trabaja

- **[analizar-antes-de-codear](./skills/analizar-antes-de-codear/SKILL.md)**: convierte un pedido abierto en dos o tres opciones con trade-offs y una recomendación, sin tocar código hasta que hay decisión.
- **[hablar-claro](./skills/hablar-claro/SKILL.md)**: sin jerga, con la ruta exacta en la UI, evidencia para cada afirmación, dónde quedó cada cosa y esperas narradas.
- **[diagnosticar-reclamos](./skills/diagnosticar-reclamos/SKILL.md)**: lleva un reclamo a un diagnóstico verificable, con producción en solo lectura, la ventana correcta y sin cuentas de demo.
- **[arreglar-de-raiz](./skills/arreglar-de-raiz/SKILL.md)**: traduce lo que se describe a la regla rota, busca el defecto en todos lados y lo corrige en su origen.

### Interfaces

- **[ui-para-gente-que-no-lee](./skills/ui-para-gente-que-no-lee/SKILL.md)**: separa lo clickeable de lo informativo, deja el color solo en las acciones, elimina saltos de layout y scroll horizontal, y cubre mobile first y accesibilidad.
- **[mostrar-datos](./skills/mostrar-datos/SKILL.md)**: datos cocinados y no crudos, con unidades, orden con sentido, gráficos con escala honesta y nada de claves internas.
- **[escribir-copy](./skills/escribir-copy/SKILL.md)**: texto corto y concreto, en el registro de la audiencia, con números que impacten.
- **[iterar-ui-con-capturas](./skills/iterar-ui-con-capturas/SKILL.md)**: previews descartables hechas con componentes reales, y rondas de feedback que se responden punto por punto sin regresiones.
- **[probar-antes-de-entregar](./skills/probar-antes-de-entregar/SKILL.md)**: el agente hace su propio QA. Toca cada botón, mide en cuatro anchos y revisa light y dark.
- **[estresar-componente](./skills/estresar-componente/SKILL.md)**: prueba un componente con el peor caso real de tus datos en una página temporal, y reporta lo que se rompe.
- **[revisar-cambio-de-interfaz](./skills/revisar-cambio-de-interfaz/SKILL.md)**: revisión de solo lectura de un diff de UI, con gravedad, estado y veredicto.
- **[seo-y-geo](./skills/seo-y-geo/SKILL.md)**: títulos, JSON-LD, HTML prerenderizado, imágenes para compartir, sitemap, robots y `llms.txt`.

### Datos, agentes y medición

- **[cuidar-datos-sensibles](./skills/cuidar-datos-sensibles/SKILL.md)**: secretos, datos personales y lo dicho en el chat no entran al repo.
- **[orquestar-subagentes](./skills/orquestar-subagentes/SKILL.md)**: el orquestador va en el modelo capaz y los subagentes en uno barato, con alcances que no se pisan, reportes cortos y sesiones por etapa.
- **[traspasar-a-otro-agente](./skills/traspasar-a-otro-agente/SKILL.md)**: prompts de traspaso con reglas negativas y una condición de cierre verificable.
- **[instrumentar-analitica](./skills/instrumentar-analitica/SKILL.md)**: cada feature define sus eventos, se excluyen las cuentas internas y los cambios se deciden con datos y se miden después.

## ciclo-de-una-tarea

Es una metodología para que un agente lleve una tarea de software de principio a fin, de forma trazable, en cualquier lenguaje, framework o repo. Usa GitHub Issues y Pull Requests como primera implementación, y todo lo específico de GitHub está aislado en dos de sus referencias.

**Qué resuelve.** Los agentes tienden a fallar de dos maneras. Se quedan cortos cuando empiezan a codear sin una tarea definida, amplían el alcance sin avisar o dicen "listo" sin haber verificado. Se pasan de largo cuando crean issues, mergean o despliegan sin que nadie se lo pida. La skill fija un ciclo con un límite claro: el agente prepara el cambio y una persona decide si entra.

**El ciclo:**

1. **Identificar la tarea.** Encontrar el issue o, si no existe, crearlo.
2. **Entender el issue.** Alcance, criterios, comentarios y dependencias.
3. **Inspeccionar el repo.** Instrucciones, estado de Git, convenciones y comandos.
4. **Planificar.** Un plan proporcional, que se confirma si la tarea es riesgosa.
5. **Aislar el trabajo.** Descubrir la rama base y crear una rama, con worktree cuando conviene.
6. **Implementar.** Ir a la causa raíz, en pasos chicos.
7. **Verificar.** Tests, lint, tipos, build, prueba en ejecución y criterios de aceptación.
8. **Entregar.** Commits y un PR vinculado al issue.
9. **Aprobación y cierre.** Una persona mergea. Después, cerrar el issue, limpiar y reportar.

**Usarla con Claude Code.** Instalá el repo con `npx skills@latest add unllamas/skills` o copiá `skills/ciclo-de-una-tarea/` a `~/.claude/skills/` (global) o a `.claude/skills/` (por proyecto). Claude Code la carga sola cuando empezás una tarea de código ("resolvé el issue #12", "arreglá este bug"). También se puede invocar con `/ciclo-de-una-tarea`. Sigue el formato abierto de Agent Skills, así que también funciona con otros agentes que leen `SKILL.md`.

**Estructura:**

```
skills/ciclo-de-una-tarea/
├── SKILL.md                          ← punto de entrada: reglas, ciclo y permisos
├── .ciclo-de-una-tarea.example.yml   ← configuración opcional de ejemplo
├── references/
│   ├── gestion-de-tareas.md          ← encontrar, validar y crear issues (GitHub)
│   ├── flujo-de-git.md               ← rama base, ramas, worktrees, sincronización, commits y limpieza
│   ├── implementacion.md             ← análisis, causa raíz, alcance, plan y dependencias
│   ├── verificacion.md               ← qué verificar y cómo reportarlo
│   └── entrega.md                    ← PR, revisión, merge, despliegue, cierre y reporte (GitHub)
└── plantillas/
    ├── plan-de-implementacion.md     ← plan proporcional a la tarea
    └── descripcion-del-pr.md         ← cuerpo del PR, si el repo no tiene uno propio
```

**Configuración por proyecto.** Es opcional. Copiá [.ciclo-de-una-tarea.example.yml](./skills/ciclo-de-una-tarea/.ciclo-de-una-tarea.example.yml) a la raíz de tu repo como `.ciclo-de-una-tarea.yml` para fijar la rama base, la sincronización, los worktrees, los nombres de rama, los commits, los comandos de verificación, la plantilla de PR, los revisores y las políticas de merge y despliegue. Sin ese archivo, el agente inspecciona el repo y pregunta lo que no puede inferir. El archivo es una guía para el agente: nada lo hace cumplir automáticamente, y no puede aflojar las reglas de seguridad.

**Autonomía y seguridad.** El agente es semiautónomo. Puede leer issues y el repo, crear el issue de la tarea si no existe, planificar, crear ramas y worktrees, implementar, correr checks, commitear, abrir PRs y comentar el issue. Necesita la autorización explícita de una persona para crear issues de seguimiento, ampliar el alcance o sumar dependencias. Nunca mergea, despliega a producción, cambia permisos o secretos ni saltea revisiones o protecciones por su cuenta. Si una persona le ordena mergear, la orden vale solo para el PR que nombró.

## Inspiración

El formato está inspirado en [emilkowalski/skills](https://github.com/emilkowalski/skills).

## Licencia

MIT
