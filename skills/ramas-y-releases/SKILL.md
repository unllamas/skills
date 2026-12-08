---
name: ramas-y-releases
description: Flujo de ramas para un repo con producción (`main`) e integración (`dev`). Lo nuevo sale de `dev` en una rama por tarea y entra por PR con squash. `dev` llega a `main` en una publicación con merge commit. Los hotfixes salen de `main` y vuelven a `dev` con un back merge. Hay un release por día y los commits siguen Conventional Commits. El agente no mergea nada sin un pedido explícito. Usar antes de crear una rama, commitear, pushear, abrir o mergear un PR, publicar, hacer un hotfix, un back merge o un release.
---

# Ramas y releases

Esta skill hace UNA cosa: que cada cambio entre por la puerta correcta y llegue hasta donde se pidió, sin pisar producción ni dejar ramas desincronizadas. Para qué significa "terminado" y cómo se reporta, ver `cerrar-el-ciclo`.

## Postura

`main` es producción: lo que entra ahí lo ve todo el mundo. `dev` es donde se junta lo que va a salir. Cada atajo (un push directo a `main`, un squash en la publicación, un hotfix sin back merge) desincroniza las dos ramas y termina en conflictos falsos, commits repetidos o un arreglo que el próximo release pisa.

Para el agente, el punto crítico es el merge. Un agente puede equivocarse de alcance (mergear una prueba como si fuera el cambio final) y no sabe qué está esperando cada persona. **El merge lo decide una persona.**

## Las ramas

| Rama | Qué es | Quién escribe |
|---|---|---|
| `main` | Producción. Cada push publica. | Solo publicaciones desde `dev` y hotfixes |
| `dev` | Integración: lo que va a salir en la próxima publicación. Tiene su propio entorno de prueba. | PRs de ramas de trabajo |
| `<tipo>/<tema>` | Una rama por tarea, que sale de `dev`: `feat/busqueda-global`, `fix/menu-movil`, `docs/guia-de-estilo` | Quien hace la tarea |
| `hotfix/<tema>` | Arreglo urgente de producción, que sale de `main` | Quien arregla |

Los nombres de rama son cortos, en `kebab-case`, sin tildes.

## Reglas duras

1. **Nunca se pushea directo a `main` ni a `dev`.** Todo entra por PR.
2. **Lo nuevo sale de `dev`, al día.** Antes de crear la rama, hacé `git fetch origin && git switch -c <tipo>/<tema> origin/dev`. Nunca desde un `dev` local que puede estar viejo.
3. **Toda tarea termina en un PR a `dev`, sin esperar que te lo pidan.** Lo siguiente que se pida en la misma conversación va a la misma rama y al mismo PR.
4. **El agente no mergea sin un pedido explícito, y solo lo que se nombró.** "Mergealo", "mergeá el #37" o "publicalo en main" son pedidos explícitos. Que la CI esté en verde, que la tarea esté terminada o que sea una prueba no son permiso. Mergear un PR no autoriza a mergear el siguiente ni a publicar. Ante la duda, no se mergea y se pregunta. Sin el pedido, el PR queda abierto con la CI en verde y se avisa con el link.
5. **Nunca `--admin`, auto-merge, `--no-verify` ni force push** a ramas compartidas.
6. **Cada tipo de merge tiene su método:**

| Merge | Método | Por qué |
|---|---|---|
| Rama de trabajo → `dev` | **Squash** | Un commit por tarea en `dev`, y el título del PR es el mensaje |
| `dev` → `main` (publicación) | **Merge commit** | `main` y `dev` comparten historia: la próxima publicación no repite commits ni trae conflictos falsos |
| `hotfix/*` → `main` | **Squash** | Un commit por arreglo |
| `main` → `dev` (back merge) | **Merge commit** | Igual que la publicación: nunca squash ni rebase |

7. **Antes de mergear se cumplen las tres condiciones:**
   - la rama está al día con su base;
   - **todos** los checks terminaron;
   - cada resultado se leyó. Separá los checks obligatorios de los opcionales y reportá los dos.
8. **Los datos también entran por `dev`.** Una actualización de datos puede borrar filas o archivos por una fuente que respondió a medias. El PR a `dev` deja verlo antes de que llegue a producción.

## Hasta dónde llevar cada pedido

| Lo que dice la persona | Hasta dónde llega el agente |
|---|---|
| (nada sobre mergear) | Rama desde `dev`, PR a `dev` con la plantilla y CI verde, y avisa con el link. **No mergea** |
| "Mergealo", "mergeá el #N" | Lo anterior más el squash a `dev` |
| "Llevalo a prod", "publicalo", "una vez pasen los CI, a main" | Lo anterior, más el PR de publicación `dev → main` con la CI verde, el merge commit, el seguimiento del deploy y la confirmación en la URL de producción |
| "A prod pero sin release" | Igual que "a prod". El release lo arma el proceso diario, no hay nada que evitar |
| "Hotfix" | Rama desde `main`, PR a `main`, y **se mergea solo si lo pidió**. Después, confirmar el back merge |

**El turno no termina esperando.** Una CI o un deploy se siguen hasta el final, con `gh pr checks <n> --watch` o `gh run watch` en segundo plano, y después se hace el paso siguiente. Cerrar con "espero a que termine la CI" deja la tarea a medias. Si de verdad falta algo que no depende del agente (un permiso, un secreto, una decisión), el último mensaje dice qué falta y quién lo tiene que hacer.

## Trabajo de todos los días

```bash
git fetch origin
git switch -c feat/mi-cambio origin/dev
# … commits …
git fetch origin && git rebase origin/dev     # al día antes de cada push
git push -u origin feat/mi-cambio
gh pr create --base dev --title "feat(web): …" --body-file /tmp/pr.md
```

Después del rebase, si entraron cambios en las instrucciones del repo (docs de procesos, skills, `AGENTS.md`), leelos antes de pushear: puede haber una regla nueva que tu cambio tenga que cumplir.

### Antes de abrir el PR

1. **Rama y base.** Estás en una rama de trabajo, que salió de `dev` (o de `main` si es un hotfix) y está al día.
2. **Revisá tu propio diff** con `git diff origin/dev...HEAD` (en un hotfix, contra `origin/main`). Tiene que haber solo lo de la tarea, sin secretos ni lockfiles de más.
3. **Documentación.** Si cambió un proceso, actualizá su documento y su skill. Si cambió un comando o una ruta, buscá el nombre viejo con `grep -rn` en la documentación.
4. **Corré** lint, tipos y tests, y anotá cada resultado.
5. **Escribí el cuerpo** con la [plantilla](plantillas/PULL_REQUEST_TEMPLATE.md) en un archivo temporal. Marcá solo lo que revisaste de verdad, tachá con el motivo lo que no aplica y dejá en "Riesgos y pendientes" lo que falló o quedó afuera.

## Publicar: de `dev` a `main`

Cuando lo que está en `dev` está probado en su entorno de prueba, y solo si se pidió publicar:

```bash
git fetch origin
gh pr create --base main --head dev --title "chore(release): $(date +%F)" --generate-notes
```

1. El PR lista lo que sale. La CI tiene que estar verde.
2. Probá el entorno de `dev` en celular y en escritorio, en las pantallas que cambiaron.
3. Mergeá con **"Create a merge commit"**, nunca con squash ni rebase.
4. Seguí el deploy y confirmá el cambio en la URL de producción.
5. Confirmá también lo que **no** tiene que estar en producción: botones o cuentas de prueba, orígenes de otros entornos, datos de demo. Si el entorno se decide en el build, mirá qué quedó compilado en el bundle de producción.
6. Si en ese camino aparece algo roto en producción, el pedido de publicar ya incluye el hotfix y su back merge. No se le devuelve el paso a la persona.

Mejor seguido y chico que de a meses. Puede haber varias publicaciones en un día: el release del día las junta.

## Hotfix

Solo para algo roto en producción que no puede esperar a la próxima publicación: una página caída, un dato mal publicado, un problema de seguridad.

```bash
git fetch origin
git switch -c hotfix/mi-arreglo origin/main
# … el arreglo mínimo, y solo ese …
git push -u origin hotfix/mi-arreglo
gh pr create --base main
```

1. El PR va a `main` con la plantilla y la CI verde. Se mergea con squash, solo con un pedido explícito.
2. **Back merge a `dev`, siempre.** Si `dev` no recibe el arreglo, la próxima publicación lo pisa y el error vuelve a producción.
3. No arrastres nada de `dev` en un hotfix. Si hace falta algo más, va por el camino normal.

## Back merge

`main` recibe commits que no pasan por `dev`: los hotfixes. Para que `dev` no quede atrás, en cada push a `main`:

- Si `dev` ya tiene todo, no se hace nada (es el caso normal después de una publicación).
- Si no, se mergea `main` en `dev` con un merge commit.
- Si hay conflicto, se abre un PR `main → dev` con la etiqueta `back-merge`, se resuelve a mano y se mergea con **merge commit**.

Lo ideal es automatizarlo con el workflow [`back-merge.yml`](plantillas/workflows/back-merge.yml). Igual, después de un hotfix **confirmá que corrió**. A mano:

```bash
git fetch origin
git switch -c chore/back-merge origin/dev
git merge --no-edit origin/main
gh pr create --base dev --title "chore: back merge main → dev"   # merge commit al mergear
```

## Releases: uno por día

Una publicación no es un release. El release es el registro, para alguien de afuera, de lo que llegó a producción **en un día**: publicaciones, hotfixes y datos, agrupados.

- **Un solo release por día**, con la fecha como etiqueta (`2026-10-17`). Si el proceso corre dos veces el mismo día, actualiza el release del día (mueve la etiqueta y rehace las notas) en vez de crear otro. Nunca un `.2`.
- **Nunca se crea a mano** ni como borrador. Lo arma el workflow [`release-del-dia.yml`](plantillas/workflows/release-del-dia.yml). Para rehacerlo, se vuelve a correr.
- Los días sin cambios no tienen release.
- Lo agregado a mano va debajo de una línea `<!-- a mano -->`, que el workflow conserva.

## Mensajes de commit y títulos de PR

[Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/):

```
<tipo>(<ámbito>): <descripción>

<cuerpo opcional: qué cambia y por qué>

<pies opcionales: BREAKING CHANGE: …, Co-Authored-By: …>
```

- **Tipo y ámbito van en inglés**, porque los leen las herramientas. **La descripción y el cuerpo van en el idioma del equipo.** La descripción empieza en minúscula y no termina en punto.
- **El ámbito es la carpeta o el paquete** (`web`, `ui`, `api`, `data`, `docs`, `ci`). Se omite si el cambio cruza todo el repo. Un ámbito nuevo se suma a la configuración de commitlint en el mismo commit.
- **Con squash, el título del PR es el commit que queda.** Tiene que entenderse solo.
- **Lo que rompe un contrato** (una columna de un CSV publicado, un endpoint público) lleva `!` y un pie `BREAKING CHANGE:` con la migración.

| Tipo | Cuándo |
|---|---|
| `feat` | Algo nuevo que se ve o se usa |
| `fix` | Arreglo de algo que andaba mal |
| `docs` | Solo documentación, procesos o skills |
| `refactor` | Cambia el código sin cambiar lo que hace |
| `perf` | Más rápido o más liviano |
| `test` | Solo pruebas |
| `build` | Dependencias y configuración del build |
| `ci` | Workflows y hooks de git |
| `style` | Formato del código (no el diseño: eso es `feat` o `fix`) |
| `chore` | Mantenimiento: datos, publicaciones, back merge |
| `revert` | Deshace un commit anterior |

Se controla con un hook `commit-msg` y, en cada PR, con el workflow [`titulo-del-pr.yml`](plantillas/workflows/titulo-del-pr.yml).

## Configuración recomendada en GitHub

| Qué | Valor |
|---|---|
| Rama por defecto | `dev`: los PRs apuntan ahí sin pensarlo y los workflows programados corren desde ahí |
| Merges permitidos | Squash y merge commit, con rebase deshabilitado |
| Título del squash | El título del PR (`squash_merge_commit_title: PR_TITLE`) |
| Reglas de `main` y `dev` | Sin borrado ni force push. Piden PR y checks obligatorios en verde |
| Checks obligatorios | La CI y el título del PR |
| Bot del back merge | Una deploy key con escritura, que puede ser excepción de las reglas. En un repo personal, el token de Actions no puede saltearlas |

**Si querés un freno técnico para los agentes**, hacé que trabajen con una identidad propia sin rol de administrador y pedí una aprobación en las reglas. Así el "pedido explícito" pasa a ser la aprobación en GitHub.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Mergea porque la CI está verde | Esperar el pedido explícito |
| "Mergealo" y además publica en `main` | Solo lo que se nombró |
| Crea la rama desde un `dev` local viejo | `git switch -c … origin/dev` después de `fetch` |
| Squash en la publicación `dev → main` | Merge commit |
| Hotfix sin back merge | Back merge en la misma sesión, y confirmarlo |
| Mergea varios PRs a la vez y publica sin probar dev | Mergear de a uno, esperar el deploy de dev, probar y recién ahí publicar |
| Hotfix que arrastra cambios de `dev` | Salir de `origin/main`, con el arreglo mínimo |
| Crea un release por cada merge, o a mano | Uno por día, lo arma el workflow |
| Actualización de datos directo a `main` | PR a `dev` |
| Cierra con "espero a que termine la CI" | Seguirla en segundo plano y hacer el paso siguiente |
| Título de PR "Update files" | `fix(web): el menú móvil no cerraba al navegar` |
