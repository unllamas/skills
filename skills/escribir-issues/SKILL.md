---
name: escribir-issues
description: Abre y mantiene issues de GitHub con tipo nativo, labels de área, título con la sección y qué cambia, y cuerpo con problema, propuesta y criterios. Usar cuando se crea o reetiqueta un issue, o dicen "abrí un issue", "anotalo" o "trackealo".
---

# Escribir issues

Esta skill hace UNA cosa: que cada issue se entienda de un vistazo y se pueda filtrar por tipo, área y estado, sin leerlo entero. Para saber cuándo una tarea está terminada, ver `cerrar-el-ciclo`.

## Postura

Un issue es una nota para no perder algo, no un documento. Si hace falta leer tres párrafos para saber qué se pide, está mal escrito. Los usuarios no leen: tampoco nosotros cuando volvemos a un issue semanas después.

## Reglas duras

1. **Buscá antes de crear.** `gh issue list --state all --search "<palabras>"`. Si ya existe, comentá ahí. Un tema, un issue.
2. **Un tipo por issue**, con el tipo nativo de GitHub (`--type`), nunca con un label:
   - **Bug**: algo no funciona como debería.
   - **Feature**: una mejora o una función nueva.
   - **Task**: trabajo interno, investigación o una decisión pendiente.
3. **Uno o más labels `area:`**, según la parte del producto o la carpeta del código. Usá los que ya existen en el repo (`gh label list --search "area:"`). Si falta uno, proponelo antes de crearlo. Las áreas propias de cada proyecto se listan en su `AGENTS.md`.
4. **`needs: decision`** solo si falta una decisión para avanzar. Se saca cuando la decisión está tomada y queda escrita en el issue.
5. **Milestones solo si el repo los usa**, y por fase del producto (`v1`, `Piloto`, `Después`), no por fecha.
6. **Relaciones**: si un issue agrupa varios entregables, los hijos van como sub-issues (`gh issue edit <padre> --add-sub-issue <hijo>`). Si uno no puede avanzar sin otro, `blocked by` en la UI del issue. Lo demás, una mención `#N` en el cuerpo.
7. **El issue de la tarea se crea sin esperar.** Si una tarea de código no tiene issue, el agente lo crea para que el PR tenga contexto. Todo lo demás (issues de seguimiento, cambios a issues que ya existen, o cuando piden "proponé") se muestra como borrador y espera el ok.

## Título

`<Sección>: <qué cambia o qué pasa>`, en el idioma del equipo, sin punto final y sin prefijos tipo `[bug]`.

- Bien: `Bandeja: filtros en un sheet en vez de tabs`
- Mal: `[Feature] Mejorar filtros`, `Update inbox`

Si toca dos o tres secciones, van separadas por coma: `Bandeja, Seguimientos y Catálogo: ...`. Si toca más, se usa el nombre del grupo (`Panel: ...`).

## Cuerpo

Solo las secciones que aportan, en este orden:

```md
<Problema en una o dos líneas. Captura si hay.>

**Propuesta**
- ...

**Criterios de aceptación**
- [ ] ...

**Para definir**
1. ...
```

- **Bug**: problema, cómo reproducirlo, qué esperabas.
- **Pregunta**: la pregunta, el contexto y dos o tres opciones con su costo, marcando la recomendada.
- Sin "Contexto adicional" vacío ni introducciones.

## Comandos

```sh
# crear
gh issue create --type Feature --label "area: inbox" \
  --title "Bandeja: ..." --body-file /tmp/issue.md

# reetiquetar
gh issue edit 22 --type Feature \
  --add-label "area: inbox,area: followups" --remove-label enhancement
```

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Pone `enhancement` o `question` como label | Tipo nativo (Feature, Task) |
| Inventa un label de área nuevo | Usar los `area:` del repo o proponer uno |
| Abre tres issues de un mismo tema | Uno, y sub-issues si se parte en entregables |
| Título en otro idioma o con `[bug]` | `<Sección>: <qué>` en el idioma del equipo |
| Cuerpo largo con contexto que nadie pidió | Problema, propuesta, criterios |
| Crea un issue de seguimiento o edita uno ajeno sin mostrar el borrador | Mostrar y esperar el ok |
