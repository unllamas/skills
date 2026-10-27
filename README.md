# Skills

Skills para agentes de código (Claude Code, Codex, Cursor y cualquier agente que lea `SKILL.md`), en español.

Salen de cientos de sesiones de trabajo real con agentes. Cada una junta las mismas correcciones que hubo que repetir una y otra vez: trabajo que quedaba a medias, explicaciones en jerga, pantallas entregadas sin probar, datos mostrados en crudo y arreglos que solo tapaban el síntoma.

Cada skill hace **una sola cosa** y tiene la misma forma: postura, reglas duras, flujo y una tabla de errores típicos del agente con lo que hay que hacer en su lugar.

## Instalar

```bash
npx skills@latest add unllamas/skills
```

O copiá la carpeta de la skill que quieras a `~/.claude/skills/` (global) o a `.claude/skills/` (por proyecto).

## Referencia

### Cómo se trabaja

- **[analizar-antes-de-codear](./skills/analizar-antes-de-codear/SKILL.md)**: convierte un pedido abierto en dos o tres opciones con trade-offs y una recomendación. No toca código hasta que hay decisión.
- **[cerrar-el-ciclo](./skills/cerrar-el-ciclo/SKILL.md)**: define "terminado". El cambio llega al destino pedido, con la CI leída entera y un reporte de entrega, y nunca se mergea sin una orden explícita.
- **[hablar-claro](./skills/hablar-claro/SKILL.md)**: sin jerga, con la ruta exacta en la UI, evidencia para cada afirmación, dónde quedó cada cosa y esperas narradas.
- **[diagnosticar-reclamos](./skills/diagnosticar-reclamos/SKILL.md)**: lleva un reclamo de cliente a un diagnóstico verificable. Producción en solo lectura, ventana correcta, sin cuentas de demo.
- **[arreglar-de-raiz](./skills/arreglar-de-raiz/SKILL.md)**: un defecto que se ve en un lugar se busca en todos y se corrige en su origen.

### Interfaces

- **[ui-para-gente-que-no-lee](./skills/ui-para-gente-que-no-lee/SKILL.md)**: separa lo clickeable de lo informativo, deja el color solo en las acciones y elimina saltos de layout y scroll horizontal. Mobile first.
- **[mostrar-datos](./skills/mostrar-datos/SKILL.md)**: datos cocinados y no crudos, con unidades, orden con sentido, gráficos con escala honesta y nada de claves internas.
- **[escribir-copy](./skills/escribir-copy/SKILL.md)**: texto corto y concreto, en el registro de la audiencia, con números que impacten.
- **[iterar-ui-con-capturas](./skills/iterar-ui-con-capturas/SKILL.md)**: rondas de feedback visual con previews hechas con componentes reales. Responde punto por punto y no permite regresiones.
- **[probar-antes-de-entregar](./skills/probar-antes-de-entregar/SKILL.md)**: el agente hace su propio QA: toca cada botón, mide en cuatro anchos y revisa light y dark.

### Datos, agentes y medición

- **[cuidar-datos-sensibles](./skills/cuidar-datos-sensibles/SKILL.md)**: secretos, datos personales y lo dicho en el chat no entran al repo.
- **[orquestar-subagentes](./skills/orquestar-subagentes/SKILL.md)**: el orquestador va en el modelo capaz y los subagentes en uno barato. Cada uno tiene un alcance que no se pisa con otro y el orquestador consolida y verifica.
- **[traspasar-a-otro-agente](./skills/traspasar-a-otro-agente/SKILL.md)**: prompts de traspaso con reglas negativas y una condición de cierre verificable.
- **[instrumentar-analitica](./skills/instrumentar-analitica/SKILL.md)**: cada feature define sus eventos, se excluyen las cuentas internas y las respuestas se dan en números concretos.

## Inspiración

El formato está inspirado en [emilkowalski/skills](https://github.com/emilkowalski/skills).

## Licencia

MIT
