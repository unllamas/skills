---
name: releases-y-changelog
description: Arma un release de GitHub por día con un workflow y lleva a mano un `CHANGELOG.md` curado, sin mantener los dos con lo mismo. Usar cuando algo llega a producción, se cierra el día, hay que armar o rehacer un release o escribir el changelog.
---

# Releases y changelog

Esta skill hace UNA cosa: que quede registrado qué llegó a producción, una sola vez y para quien lo va a leer. Cómo llega un cambio a producción está en `ramas-y-releases`. Cómo agrupar las notas por tipo de commit y calcular una versión está en `escribir-commits`.

## Postura

Hay dos registros y cada uno tiene un lector distinto:

| | Release de GitHub | `CHANGELOG.md` |
|---|---|---|
| Qué es | La lista automática de los PRs que llegaron a `main` en el día | El texto curado de lo que cambió |
| Para quién | Quien desarrolla y quiere ver qué PR entró | Quien usa el producto |
| Quién lo escribe | El workflow, nunca a mano | Una persona o un agente, a mano |
| Cuándo | Cada noche, solo | Mirando el release del día |

El release es la fuente y el changelog es la traducción. Nadie copia PRs a mano en el release ni pega títulos de PR en el changelog.

## Reglas duras

1. **Un solo release por día**, con la fecha como etiqueta (`2026-10-17`). Si el proceso corre dos veces el mismo día, actualiza el release del día (mueve la etiqueta y rehace las notas). Nunca un `.2`.
2. **El release nunca se crea a mano** ni como borrador. Lo arma el workflow [`release-del-dia.yml`](plantillas/workflows/release-del-dia.yml). Para rehacerlo, se vuelve a correr.
3. **Los días sin cambios no tienen release** ni sección en el changelog.
4. **Lo agregado a mano en un release** va debajo de una línea `<!-- a mano -->`, que el workflow conserva.
5. **El `CHANGELOG.md` se escribe a mano**, en la raíz, una sección por día con la misma fecha que el release. Nunca con un generador ni con los títulos de los PRs.
6. **Se escribe para quien usa el producto**: qué puede hacer ahora, qué cambió para esa persona, qué dejó de fallar. Sin nombres de archivos, PRs, refactors ni cambios internos que no se notan.
7. **Va en su propio PR** (`docs: changelog del 2026-10-17`), por el mismo camino que cualquier cambio. Si el día ya tiene sección, se edita esa. En un repo sin release del día, la línea va en el mismo PR que el cambio, bajo la fecha en que se mergea.

## Formato del `CHANGELOG.md`

La [plantilla](plantillas/CHANGELOG.md) arranca así:

```md
# Changelog

## 2026-10-17

### Agregado
- Buscador en la bandeja: encontrás un pedido por cliente o por número.

### Cambiado
- Los filtros de la bandeja se abren en un panel desde abajo en el celular.

### Arreglado
- El menú del celular se cerraba solo al tocar un enlace.
```

- Días de más nuevo a más viejo.
- Solo las secciones que tienen algo: **Agregado**, **Cambiado** y **Arreglado**, en ese orden.
- Una línea por cambio, en el idioma del producto. Si un cambio necesita explicación, una oración más, no un párrafo.
- Lo que rompe algo para quien usa el producto (una URL que cambia, un dato que ya no está) va primero en **Cambiado** y dice qué hacer.

## Flujo

1. Al cerrar el día, o al día siguiente, abrí el release del día: `gh release view <fecha>`.
2. Juntá los PRs por lo que cambia para la persona, no por PR. Tres PRs del mismo buscador son una línea.
3. Descartá lo que no se nota afuera: `refactor`, `test`, `ci`, `build`, `chore`. Los tipos de los commits hacen el primer filtro (`escribir-commits`).
4. Escribí la sección del día y abrí el PR.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Crea un release por cada merge, o a mano | Uno por día, lo arma el workflow |
| Crea `2026-10-17.2` | Actualizar el release del día |
| Pega los títulos de los PRs en el changelog | Contar qué cambió para quien usa el producto |
| Anota refactors y cambios de CI en el changelog | Solo lo que se nota afuera |
| Mantiene la lista de PRs a mano en el release | La arma el workflow |
| Escribe el changelog antes de que el cambio llegue a producción | Mirando el release del día |
| Una sección por PR o por publicación | Una por día |
