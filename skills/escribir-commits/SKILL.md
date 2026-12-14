---
name: escribir-commits
description: Escribe commits y títulos de PR en Conventional Commits para que el historial se pueda filtrar por tipo y alcance y de ahí salgan las notas, la versión y el changelog de cada release. Usar cuando se commitea, se titula un PR o se arma un release.
---

# Escribir commits

Esta skill hace UNA cosa: que cada commit que llega a la rama principal sea un dato que una herramienta pueda leer y una persona pueda entender, para que un release se arme leyendo el historial y no adivinando. Por qué rama entra cada cambio está en `ramas-y-releases`. El release del día y el `CHANGELOG.md` están en `releases-y-changelog`.

## Postura

Un release responde tres preguntas: qué entró, qué cambia para quien lo usa y si rompe algo. Si los commits dicen "cambios", "fix" o "wip", alguien tiene que abrir cada PR para responderlas. Con [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/) cada commit ya trae la respuesta en su primera línea:

```
feat(bandeja)!: el buscador encuentra pedidos por cliente o por número
│    │       │  └─ descripción: lo que cambia, para leerla en una lista de release
│    │       └─ rompe un contrato: sube la versión mayor
│    └─ ámbito: qué parte del producto, para agrupar
└─ tipo: en qué sección del release va y cuánto sube la versión
```

El tipo es una clasificación, no un adorno. Un `chore` mal puesto desaparece de las notas y un `feat` mal puesto sube una versión que no tenía que subir.

## Reglas duras

1. **Formato:** `<tipo>(<ámbito>)<!>: <descripción>`, con cuerpo y pies opcionales separados por una línea en blanco.
2. **Tipo y ámbito en inglés y en minúscula**, porque los leen las herramientas. **La descripción y el cuerpo en el idioma del equipo**, en minúscula, en presente y sin punto final.
3. **El tipo se elige por el efecto para quien usa el producto**, no por lo que se tocó. Un cambio en el código que arregla un error visible es `fix`, aunque haya sido un refactor grande.
4. **Un commit, un tipo.** Si un cambio es `feat` y `fix` a la vez, son dos commits (o dos PRs). Con squash, el título del PR es el commit que queda, así que el PR tiene que tener un solo tipo.
5. **La descripción dice qué cambia, no qué archivo se tocó**, y se entiende sin abrir el diff: `fix(web): el menú del celular se cerraba al tocar un enlace`, nunca `fix: arreglo en Menu.tsx`.
6. **Lo que rompe un contrato lleva `!` y un pie `BREAKING CHANGE:`** que dice qué hacer para migrar. Contrato es todo lo que alguien de afuera usa: un endpoint, una columna de un CSV publicado, una URL, una variable de entorno, una opción de configuración.
7. **Los pies van al final, uno por línea:** `BREAKING CHANGE:`, `Closes #12`, `Refs #8`, `Co-Authored-By:`. El número de issue no va en la descripción.
8. **El ámbito es una lista cerrada del repo** (`web`, `api`, `ui`, `data`, `docs`, `ci`…), la misma en todos los commits. Si el cambio cruza todo el repo, se omite. No se inventa un ámbito por commit.
9. **Lo que llega a la rama principal pasa por el control:** el workflow [`titulo-del-pr.yml`](plantillas/workflows/titulo-del-pr.yml) como check obligatorio del PR y, si el equipo quiere, un hook `commit-msg` local.

## Los tipos y qué hacen en un release

| Tipo | Cuándo | Notas del release | `CHANGELOG.md` | Versión |
|---|---|---|---|---|
| `feat` | Algo nuevo que se ve o se usa | Nuevo | Agregado | menor |
| `fix` | Arreglo de algo que fallaba | Arreglos | Arreglado | parche |
| `perf` | Lo mismo, más rápido o más liviano | Mejoras | Cambiado, si se nota | parche |
| `refactor` | Cambia el código, no el comportamiento | Interno | — | — |
| `docs` | Documentación, procesos o skills | Documentación | Solo si es para quien usa el producto | — |
| `test`, `build`, `ci` | Tests, dependencias y build, workflows | Interno | — | — |
| `style` | Formato del código, no el diseño | Interno | — | — |
| `chore` | Datos, publicaciones, back merge, mantenimiento | Interno | — | — |
| `revert` | Deshace un commit anterior | Según lo que revierte | Si lo revertido ya estaba publicado | Según lo que revierte |
| cualquiera con `!` | Rompe un contrato | Rompe, arriba de todo | Primero en Cambiado, con qué hacer | mayor |

Antes de la `1.0.0`, lo que rompe sube la menor y no la mayor. Un `revert` lleva como descripción el título que revierte y un pie `Refs: <sha>`.

## Ejemplos

| En vez de | Escribir |
|---|---|
| `Update files` | `fix(web): el menú del celular se cerraba al tocar un enlace` |
| `feat: agrego buscador y arreglo filtros` | Dos PRs: `feat(bandeja): buscador de pedidos por cliente o número` y `fix(bandeja): los filtros no se limpiaban al cambiar de pestaña` |
| `fix: #42` | `fix(api): la exportación cortaba los pedidos con más de 100 ítems` y abajo `Closes #42` |
| `feat(Bandeja): Agregué el buscador.` | `feat(bandeja): buscador de pedidos por cliente o número` |
| `chore: cambio el nombre de la columna total` (en un CSV publicado) | `feat(data)!: la columna total pasa a llamarse monto` con `BREAKING CHANGE: los que leen el CSV tienen que usar monto en lugar de total` |
| `refactor: nuevo cálculo de envío` (que cambia el precio que se ve) | `fix(checkout): el envío se cobraba dos veces en pedidos con descuento` |

Un commit completo:

```
feat(api)!: los pedidos se paginan de a 50

El listado traía todos los pedidos y se cortaba con más de 2000.

BREAKING CHANGE: /api/pedidos devuelve { items, siguiente }. Para leer todo,
seguí pidiendo con ?cursor=<siguiente> hasta que venga vacío.
Closes #57
```

## Cómo se arma un release con el historial

**Ver qué entró, por tipo.** Entre el último release y ahora:

```bash
PREV="$(git describe --tags --abbrev=0)"
git log --format='%s' "$PREV"..origin/main | grep -E '^feat(\(|!|:)'                # lo nuevo
git log --format='%s' "$PREV"..origin/main | grep -E '^fix(\(|!|:)'                 # los arreglos
git log --format='%s%n%b' "$PREV"..origin/main | grep -E '^[a-z]+(\([^)]*\))?!:|^BREAKING CHANGE:'  # lo que rompe
git log --format='%s' "$PREV"..origin/main | grep -E '^[a-z]+\(bandeja\)'           # un ámbito
```

**Notas del release agrupadas por tipo.** Las notas que genera GitHub agrupan por labels, no por el título. El workflow [`etiquetar-por-tipo.yml`](plantillas/workflows/etiquetar-por-tipo.yml) le pone a cada PR la label `tipo:<tipo>` (y `rompe` si lleva `!`) según su título, y [`release.yml`](plantillas/release.yml), copiado a `.github/release.yml`, arma las secciones. Así, el release del día de `releases-y-changelog` sale agrupado solo, sin tocar su workflow. Los PRs que ya estaban mergeados no tienen label: se etiquetan a mano o quedan en "Otros".

**La versión, si el repo usa números.** Una librería o una API pública con versiones (`v1.4.2`) calcula el salto desde el historial, sin discutirlo:

```bash
PREV="$(git describe --tags --abbrev=0 --match 'v*')"
LOG="$(git log --format='%s%n%b' "$PREV"..origin/main)"
if   grep -qE '^[a-z]+(\([^)]*\))?!:|^BREAKING CHANGE:' <<<"$LOG"; then echo mayor
elif grep -qE '^feat(\([^)]*\))?:' <<<"$LOG"; then echo menor
elif grep -qE '^(fix|perf)(\([^)]*\))?:' <<<"$LOG"; then echo parche
else echo "sin release: no hay nada que se note afuera"
fi
```

Para automatizarlo entero (versión, etiqueta, notas y PR de release) existen herramientas como `release-please` o `semantic-release`, que leen estos mismos tipos. Se suman solo si el equipo lo pide, porque son otra pieza que mantener.

**El `CHANGELOG.md`.** Los tipos filtran: `feat` va a Agregado, `fix` a Arreglado, lo que rompe y `perf` que se nota a Cambiado, y el resto queda afuera. La línea se escribe igual a mano, para quien usa el producto, como dice `releases-y-changelog`. Tres `feat(bandeja)` del mismo buscador son una sola línea.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| `fix: cambios` o `Update files` | Una descripción que se entienda en una lista de release, sin abrir el diff |
| Usa `chore` para algo que se ve | `feat` o `fix`: un `chore` no aparece en las notas |
| Usa `feat` para un refactor | `refactor`, o el tipo del efecto visible |
| Mezcla un `feat` y un `fix` en un PR con squash | Partirlo en dos PRs |
| Renombra una columna o un endpoint sin `!` | `!` y `BREAKING CHANGE:` con la migración |
| Escribe la descripción en inglés o con mayúscula y punto | Idioma del equipo, minúscula, sin punto |
| Inventa un ámbito nuevo en cada commit | Usar la lista del repo, o ninguno |
| Pone el número de issue en la descripción | Pie `Closes #N` |
| Cambia el título del PR después del merge y espera que cambie el commit | Corregirlo antes de mergear: con squash, el título es el commit |
| Decide la versión mirando el diff | Calcularla desde los tipos del historial |
