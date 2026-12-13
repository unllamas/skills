# Flujo de Git

Cómo se prepara un espacio de trabajo aislado, se mantiene al día con la base, se commitea sin pisar nada y se limpia al final. Corresponde a las etapas 3, 5 y 9 del ciclo.

Usa Git estándar. Los nombres que aparecen entre `<…>` se descubren en cada repo. Ningún nombre de rama está fijado de antemano.

## 1. Inspeccionar el estado del repo

Antes de tocar nada, mirá:

```sh
git status                 # rama actual, cambios sin commitear, archivos sin seguimiento
git worktree list          # otros worktrees y qué rama tiene cada uno
git remote -v              # remotos
git log --oneline -5       # dónde está HEAD
```

Fijate también en:

- **Operaciones a medio hacer**: un rebase, un merge o un cherry-pick sin terminar. No los continúes ni los abortes: son de la persona. Avisale.
- **Cambios sin commitear o archivos nuevos**: son trabajo de alguien. Se preservan (sección 7).
- **Si estás dentro de un worktree** creado por otra sesión o por otra herramienta: respetá sus convenciones.

## 2. Descubrir la rama base

La rama base es de donde sale la rama de trabajo y adonde apunta el PR. **Nunca asumas que es `main`, `master` o `develop`.** Buscala en este orden y quedate con la primera fuente que la defina:

1. Lo que diga la persona en la conversación.
2. `base_branch` en `.ciclo-de-una-tarea.yml`, si existe.
3. Las instrucciones del repo: `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `README` o documentación de procesos.
4. El issue: algunos indican la rama destino o el milestone que la determina.
5. La rama por defecto del remoto:
   ```sh
   git symbolic-ref --short refs/remotes/<remoto>/HEAD
   # o, si no está configurada:
   git remote show <remoto>     # línea "HEAD branch"
   ```
6. A qué rama apuntan los PRs recientes que ya se mergearon.

Si las fuentes se contradicen (por ejemplo, la rama por defecto es una pero la documentación pide otra para el trabajo nuevo), gana la documentación. Si sigue sin estar claro, preguntá una vez, al empezar.

## 3. Nombrar y crear la rama

**El nombre** sigue, en este orden: la convención del repo, el patrón de `.ciclo-de-una-tarea.yml` o, si no hay ninguno, `<tipo>/<número-de-issue>-<tema-corto>` en `kebab-case` y sin tildes (por ejemplo, `fix/123-fecha-vacia`).

Antes de crearla, comprobá que no exista ni local ni en el remoto. Si existe, puede ser trabajo de otra persona o de otra sesión: preguntá antes de reutilizarla.

**La rama sale de la base actualizada en el remoto**, no de una copia local vieja:

```sh
git fetch <remoto>
git switch -c <rama> <remoto>/<base>
```

Nunca trabajes directo sobre la rama base ni sobre otra rama de integración.

## 4. Worktrees

Un worktree es una segunda copia de trabajo del mismo repo, con su propia rama. Está disponible, pero **no es obligatorio**.

| Conviene un worktree | Alcanza una rama en la copia actual |
|---|---|
| La copia actual tiene cambios sin commitear que no son de la tarea | La copia está limpia |
| Hay otras sesiones o agentes trabajando en el mismo repo | Nadie más está usando la copia |
| La persona va a seguir trabajando en su copia mientras tanto | La tarea es corta y nadie la espera |
| Hay que comparar o correr dos versiones a la vez | Es un solo cambio, sin comparación |

La preferencia del proyecto puede estar en `worktrees.preference` de `.ciclo-de-una-tarea.yml`.

```sh
git worktree add <ruta> -b <rama> <remoto>/<base>
```

Al usarlos, tené en cuenta que:

- Van donde diga la convención del repo o la herramienta que se use. Si no hay convención, van **fuera** de la carpeta del repo, para que no aparezcan como archivos sin seguimiento.
- Una rama solo puede estar activa en un worktree a la vez.
- Cada worktree necesita sus dependencias y su build. Instalá con el gestor del proyecto y sin cambiar el lockfile.
- Los archivos ignorados por Git (configuración local, `.env`) no se copian. Si la tarea los necesita, pedíselos a la persona. No los copies por tu cuenta si tienen secretos.

## 5. Aislamiento entre trabajos simultáneos

- Trabajá solo en tu rama y en tu worktree. No hagas checkout, commits ni rebase en ramas o worktrees de otros.
- No uses el stash como lugar de paso: en muchos entornos es compartido entre worktrees y sesiones. Para guardar algo, hacé un commit temporal en tu propia rama.
- Si dos tareas tocan los mismos archivos, avisá: es probable que haya conflictos y conviene acordar el orden.

## 6. Sincronizar con la base

Mantené la rama al día con la base para que los conflictos aparezcan temprano y sean chicos.

**Cuándo:** al empezar (ya resuelto en la sección 3), antes de abrir el PR, cuando la tarea dura más de lo previsto o la base se movió mucho, y cuando la CI o una revisión lo piden.

**Cómo:** con la estrategia del repo (`sync.strategy` en la configuración o lo que diga la documentación). Si no hay ninguna definida:

- Si la rama todavía no se pusheó, o solo la usás vos, podés hacer rebase sobre la base.
- Si ya está publicada y otra persona puede tenerla, mergeá la base en la rama. No reescribas un historial compartido sin autorización.

```sh
git fetch <remoto>
git rebase <remoto>/<base>     # o: git merge <remoto>/<base>
```

**Conflictos:** resolvelos entendiendo los dos lados, no eligiendo "el mío" o "el de ellos" a ciegas. Si el conflicto toca lógica de otra persona y no está claro qué debería pasar, preguntá. Después de sincronizar, volvé a verificar ([verificacion.md](verificacion.md)) y, si cambiaron las instrucciones del repo, leelas: puede haber una regla nueva que tu cambio tenga que cumplir.

## 7. Preservar los cambios de la persona

Los cambios que ya estaban antes de que empezaras no son tuyos. Nunca, sin autorización explícita:

- `git reset --hard`, `git checkout -- <archivos>`, `git restore` sobre archivos que no tocaste.
- `git clean`, sobre todo con `-f`, `-d` o `-x`.
- `git stash` de cambios ajenos.
- Commitear archivos que no son de la tarea.

Si la copia actual tiene cambios ajenos y necesitás un espacio limpio, usá un worktree (sección 4) o preguntá.

## 8. Staging y commits seguros

- **Agregá por ruta**, no con `git add -A` ni `git add .` a ciegas. Antes de commitear, revisá lo que entra:
  ```sh
  git add <archivos-de-la-tarea>
  git diff --staged
  ```
- **Nada que no deba entrar:** secretos, credenciales, `.env`, archivos generados, builds, cambios de formato en archivos que no tocaste ni cambios en el lockfile sin una dependencia nueva.
- **Commits chicos y coherentes:** cada uno es un paso que se entiende solo y, si se puede, deja el repo funcionando.
- **El mensaje** sigue la convención de [entrega.md](entrega.md).
- **No saltees los hooks** (`--no-verify`). Si un hook falla, es un check que falló: arreglalo o reportalo.

**Push:** pusheá tu rama con seguimiento (`git push -u <remoto> <rama>`). No hagas force push a ramas compartidas. En tu propia rama, después de un rebase, usá `--force-with-lease` y nunca `--force` a secas, salvo que el repo lo prohíba.

## 9. Limpieza segura

La limpieza se hace después de que el PR se mergeó, o cuando la persona lo pide. Antes de borrar nada, comprobá:

```sh
git status                              # nada sin commitear
git log <remoto>/<rama>..<rama>         # nada sin pushear (debe salir vacío)
```

Después:

```sh
git worktree remove <ruta>        # sin --force, salvo que la persona lo confirme
git branch -d <rama>              # -d, no -D: falla si la rama no está integrada
```

- Si `-d` se niega porque el merge fue squash o rebase, comprobá en el remoto que el PR está mergeado antes de usar `-D`.
- La rama remota se borra solo si el repo no lo hace automáticamente al mergear y la convención lo pide.
- Nunca borres ramas, worktrees ni stashes que no creaste.
- Si la limpieza no se puede hacer (el PR no se mergeó, hay trabajo sin pushear), no se hace: queda anotado en el reporte final.
