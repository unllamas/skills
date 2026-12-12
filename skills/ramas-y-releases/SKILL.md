---
name: ramas-y-releases
description: Lleva cada cambio por la rama correcta, de `dev` a `main` y con hotfix y back merge, en Conventional Commits y sin mergear sin pedido. Usar cuando hay que crear una rama, commitear, abrir o mergear un PR, publicar, hacer un hotfix o un back merge.
---

# Ramas y releases

Esta skill hace UNA cosa: que cada cambio entre por la puerta correcta y llegue hasta donde se pidió, sin pisar producción ni dejar ramas desincronizadas. Para qué significa "terminado" y cómo se reporta, ver `cerrar-el-ciclo`. El release del día y el `CHANGELOG.md` están en `releases-y-changelog`.

## Postura

`main` es producción: lo que entra ahí lo ve todo el mundo. `dev` es donde se junta lo que va a salir. Cada atajo (un push directo a `main`, un squash en la publicación, un hotfix sin back merge) desincroniza las dos ramas y termina en conflictos falsos, commits repetidos o un arreglo que la próxima publicación pisa.

Para el agente, el punto crítico es el merge. Un agente puede equivocarse de alcance (mergear una prueba como si fuera el cambio final) y no sabe qué está esperando cada persona. **El merge lo decide una persona.**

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

7. **Antes de mergear se cumplen las tres condiciones:** la rama está al día con su base, **todos** los checks terminaron y cada resultado se leyó. Separá los checks obligatorios de los opcionales y reportá los dos.
8. **Los datos también entran por `dev`.** Una actualización de datos puede borrar filas o archivos por una fuente que respondió a medias. El PR a `dev` deja verlo antes de que llegue a producción.

## Las ramas

| Rama | Qué es | Quién escribe |
|---|---|---|
| `main` | Producción. Cada push publica. | Solo publicaciones desde `dev` y hotfixes |
| `dev` | Integración: lo que va a salir en la próxima publicación. Tiene su propio entorno de prueba. | PRs de ramas de trabajo |
| `<tipo>/<tema>` | Una rama por tarea, que sale de `dev`: `feat/busqueda-global`, `fix/menu-movil` | Quien hace la tarea |
| `hotfix/<tema>` | Arreglo urgente de producción, que sale de `main` | Quien arregla |

Los nombres de rama son cortos, en `kebab-case`, sin tildes. Un repo chico puede trabajar solo con `main`: las ramas de trabajo salen de `main` y entran por PR con squash, y no hay publicación ni back merge.

## Hasta dónde llevar cada pedido

| Lo que dice la persona | Hasta dónde llega el agente |
|---|---|
| (nada sobre mergear) | Rama desde `dev`, PR a `dev` con la plantilla y CI verde, y avisa con el link. **No mergea** |
| "Mergealo", "mergeá el #N" | Lo anterior más el squash a `dev` |
| "Llevalo a prod", "publicalo", "una vez pasen los CI, a main" | Lo anterior, más el PR de publicación `dev → main` con la CI verde, el merge commit, el seguimiento del deploy y la confirmación en la URL de producción |
| "A prod pero sin release" | Igual que "a prod". El release lo arma el proceso diario (`releases-y-changelog`) |
| "Hotfix" | Rama desde `main`, PR a `main`, y **se mergea solo si lo pidió**. Después, confirmar el back merge |

**El turno no termina esperando.** Una CI o un deploy se siguen hasta el final, con `gh pr checks <n> --watch` o `gh run watch` en segundo plano, y después se hace el paso siguiente. Si de verdad falta algo que no depende del agente (un permiso, un secreto, una decisión), el último mensaje dice qué falta y quién lo tiene que hacer.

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

Antes de abrir el PR, revisá tu propio diff con `git diff origin/dev...HEAD` (en un hotfix, contra `origin/main`): solo lo de la tarea, sin secretos ni lockfiles de más. Lint, tipos, tests y documentación, según `convenciones-de-codigo`. El cuerpo va con la [plantilla](plantillas/PULL_REQUEST_TEMPLATE.md): marcá solo lo que revisaste de verdad y dejá en "Riesgos y pendientes" lo que falló o quedó afuera.

## Publicar: de `dev` a `main`

Cuando lo que está en `dev` está probado en su entorno de prueba, y solo si se pidió publicar:

```bash
gh pr create --base main --head dev --title "chore(release): $(date +%F)" --generate-notes
```

1. La CI tiene que estar verde, y el entorno de `dev` probado en celular y en escritorio en las pantallas que cambiaron.
2. Mergeá con **"Create a merge commit"**, nunca con squash ni rebase.
3. Seguí el deploy y confirmá el cambio en la URL de producción.
4. Confirmá también lo que **no** tiene que estar en producción: botones o cuentas de prueba, orígenes de otros entornos, datos de demo. Si el entorno se decide en el build, mirá qué quedó compilado en el bundle.
5. Si en ese camino aparece algo roto en producción, el pedido de publicar ya incluye el hotfix y su back merge.

Mejor seguido y chico que de a meses.

## Hotfix y back merge

Un hotfix es solo para algo roto en producción que no puede esperar: una página caída, un dato mal publicado, un problema de seguridad. Sale de `origin/main` con el arreglo mínimo y nada de `dev`, va por PR a `main` y se mergea con squash solo con un pedido explícito.

**Después, back merge a `dev`, siempre.** Si `dev` no recibe el arreglo, la próxima publicación lo pisa. Si `dev` ya tiene todo, no se hace nada. Si no, se mergea `main` en `dev` con merge commit, y si hay conflicto, por un PR `main → dev` con la etiqueta `back-merge`. Lo ideal es automatizarlo con [`back-merge.yml`](plantillas/workflows/back-merge.yml) y confirmar que corrió. A mano:

```bash
git switch -c chore/back-merge origin/dev
git merge --no-edit origin/main
gh pr create --base dev --title "chore: back merge main → dev"   # merge commit al mergear
```

## Mensajes de commit y títulos de PR

[Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/): `<tipo>(<ámbito>): <descripción>`, con cuerpo y pies (`BREAKING CHANGE:`, `Co-Authored-By:`) opcionales.

- **Tipo y ámbito van en inglés**, porque los leen las herramientas. **La descripción y el cuerpo van en el idioma del equipo**, en minúscula y sin punto final.
- **El ámbito es la carpeta o el paquete** (`web`, `ui`, `api`, `data`, `docs`, `ci`). Se omite si el cambio cruza todo el repo.
- **Con squash, el título del PR es el commit que queda.** Tiene que entenderse solo.
- **Lo que rompe un contrato** (una columna de un CSV publicado, un endpoint público) lleva `!` y un pie `BREAKING CHANGE:` con la migración.
- **Tipos**: `feat` (algo nuevo que se ve o se usa), `fix` (arreglo), `docs` (documentación, procesos o skills), `refactor`, `perf`, `test`, `build`, `ci`, `style` (formato del código, no el diseño), `chore` (datos, publicaciones, back merge) y `revert`.

Se controla con un hook `commit-msg` y, en cada PR, con el workflow [`titulo-del-pr.yml`](plantillas/workflows/titulo-del-pr.yml).

## Configuración recomendada en GitHub

| Qué | Valor |
|---|---|
| Rama por defecto | `dev`: los PRs apuntan ahí sin pensarlo |
| Merges permitidos | Squash y merge commit, con rebase deshabilitado |
| Título del squash | El título del PR (`squash_merge_commit_title: PR_TITLE`) |
| Reglas de `main` y `dev` | Sin borrado ni force push. Piden PR y checks obligatorios en verde |
| Checks obligatorios | La CI y el título del PR |
| Bot del back merge | Una deploy key con escritura, que puede ser excepción de las reglas |

**Si querés un freno técnico para los agentes**, hacé que trabajen con una identidad propia sin rol de administrador y pedí una aprobación en las reglas. Así el "pedido explícito" pasa a ser la aprobación en GitHub.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Mergea porque la CI está verde | Esperar el pedido explícito |
| "Mergealo" y además publica en `main` | Solo lo que se nombró |
| Crea la rama desde un `dev` local viejo | `git switch -c … origin/dev` después de `fetch` |
| Squash en la publicación `dev → main` | Merge commit |
| Hotfix sin back merge | Back merge en la misma sesión, y confirmarlo |
| Mergea varios PRs a la vez y publica sin probar dev | De a uno, probar dev y recién ahí publicar |
| Hotfix que arrastra cambios de `dev` | Salir de `origin/main`, con el arreglo mínimo |
| Actualización de datos directo a `main` | PR a `dev` |
| Cierra con "espero a que termine la CI" | Seguirla en segundo plano y hacer el paso siguiente |
| Título de PR "Update files" | `fix(web): el menú móvil no cerraba al navegar` |
