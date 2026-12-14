# Instrucciones para agentes

Este archivo es la única fuente de instrucciones del repo. `CLAUDE.md` solo lo importa, así que Claude Code, Codex y cualquier otro agente leen lo mismo. Se edita acá y en ningún otro lado.

## Qué es este repo

Skills en español para agentes de código. Cada skill es una carpeta en `skills/<nombre>/` con un `SKILL.md`. Es lo que se instala con `npx skills add unllamas/skills`.

## Dónde va cada cosa

| Ruta | Qué es |
|---|---|
| `skills/` | La única copia de las skills. Se edita acá. |
| `.agents/skills` | Symlink a `skills/`, para Codex y los agentes que leen `.agents/`. |
| `.claude/skills` | Symlink a `skills/`, para Claude Code. |
| `AGENTS.md` | Las instrucciones del repo, para todos los agentes. |
| `CLAUDE.md` | Solo `@AGENTS.md`. No se escribe nada más ahí. |

Para sumar un agente que busca las skills en otra carpeta, se agrega otro symlink a `skills/` (`ln -s ../skills .<agente>/skills`). Nunca una copia.

En Windows, los symlinks necesitan el modo desarrollador activado y `git config core.symlinks true` antes de clonar.

## Escribir una skill

- **Una sola cosa por skill**, en español, con el nombre de la carpeta en `kebab-case` igual al `name` del frontmatter.
- **Esqueleto**: `# Título`, una línea con «Esta skill hace UNA cosa: …», y después **Postura**, **Reglas duras** y **Errores típicos del agente**, siempre y en ese orden. **Flujo**, **Formato** y cualquier sección propia van entre Reglas duras y Errores típicos.
- **Description**: dos oraciones, como máximo 300 caracteres. La primera dice qué hace y empieza con un verbo. La segunda empieza con «Usar cuando…». Las referencias a otras skills van en el cuerpo y no en la description.
- **Errores típicos del agente** es una tabla con lo que hace el agente y lo que hay que hacer en su lugar (`Lo que hace | Qué hacer`).
- Si una skill se suma, se renombra o se borra, el índice del README cambia en el mismo commit.
- `python scripts/revisar-skills.py` (con `pyyaml`) revisa el frontmatter, la description y el esqueleto. Corre en cada PR que toca `skills/`.

## Git

- Cada tarea sigue `skills/ciclo-de-una-tarea`: issue primero, rama propia, verificación y PR vinculado. El merge lo decide una persona.
- Una rama por tarea desde `main` (`feat/…`, `fix/…`, `docs/…`), PR a `main` con squash. `main` es lo que se publica.
- Commits y títulos de PR en Conventional Commits, con la descripción en español (`feat: …`, `fix: …`).
- Issues según `skills/escribir-issues`.
- Cada PR que cambia algo para quien instala las skills suma su línea en `CHANGELOG.md`, bajo la fecha en que se mergea (`skills/releases-y-changelog`). Este repo no tiene release del día.
