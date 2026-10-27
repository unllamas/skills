---
name: cuidar-datos-sensibles
description: Qué nunca entra a un repo, un commit, un PR, un nombre de rama, un log ni la documentación. Esto incluye secretos, datos personales propios o de terceros, cuentas mezcladas entre trabajo y personal, y lo que se habló en el chat sin declararlo público. Incluye cómo anonimizar, qué hacer si algo ya se filtró y la regla de no publicar datos que la fuente no publica. Usar antes de cada commit, al escribir documentación, al configurar credenciales o cuentas, y al trabajar con datos de personas.
---

# Cuidar datos sensibles

Esta skill hace UNA cosa: que nada privado quede trackeado. No cubre seguridad de aplicaciones en general. Cubre lo que el agente mismo escribe, commitea y publica.

## Postura

Lo que entra a un repo público queda para siempre: en el historial, en los forks y en los caches. Un mail personal en un archivo de configuración, un token en un ejemplo o un comentario que menciona algo que la persona contó en confianza son filtraciones, aunque se borren en el commit siguiente.

El chat no es documentación. Que la persona te haya contado algo para darte contexto no significa que quiera verlo escrito en un README.

## Reglas duras

### Secretos

1. **Nunca en el repo.** Ni en `.env` commiteados, ni en ejemplos, ni en tests, ni en logs pegados en un PR. Usá el gestor de secretos del proyecto o variables de entorno locales ignoradas por git.
2. **Revisá el diff antes del commit.** Buscá tokens, keys, URLs con credenciales y mails. `git diff --cached` antes de cada commit con datos o configuración.
3. **Los secretos los carga una persona.** Si un secreto tiene que llegar a un servicio, preferí que lo cargue la persona o que vaya directo del gestor al servicio, sin pasar por archivos del repo ni por el chat.
4. **Reutilizá credenciales existentes.** No pidas una key nueva si ya hay una configurada que sirve. Cada credencial nueva es superficie nueva.

### Datos personales

5. **Nada de mails, teléfonos o nombres personales** en código, documentación, commits ni fixtures. Para ejemplos, usá dominios reservados (`ejemplo.com`, `example.com`).
6. **Cuenta correcta.** Si la persona tiene una cuenta de trabajo y una personal, verificá con cuál está autenticado cada CLI o integración antes de operar. Un proyecto personal no se opera con la cuenta del trabajo, ni al revés.
7. **Si hay que guardar un dato personal, anonimizalo.** Normalizalo (formato estándar, minúsculas, sin espacios) y hashealo, por ejemplo con SHA-256. Guardá solo lo necesario para contar o deduplicar, nunca para identificar.
8. **No publiques lo que la fuente no publica.** Si trabajás con datos públicos, mostrá solo lo que la fuente oficial ya hace público. Los anexos o campos con datos personales no se descargan, aunque estén accesibles.
9. **Trazabilidad anónima.** Para medir uso alcanza con "cuántas veces", no hace falta "quién".

### Lo dicho en el chat

10. **El contexto no se documenta solo.** Planes, nombres, clientes o temas que la persona mencionó en la conversación no van a commits, ramas, PRs ni docs, salvo que diga explícitamente que se publiquen.
11. **Si te pide borrar algo, borrá el rastro.** "Sin referencias" incluye el texto visible, los comentarios, los nombres de archivos y de ramas, los mensajes de commit y las descripciones de PR.

### Seguridad de terceros

12. **No busques vulnerabilidades en sistemas ajenos.** Si al trabajar encontrás una, no la explotes ni la publiques en el repo. Registrala por el canal privado del proyecto para reportarla a quien corresponda.

## Si algo ya se filtró

1. **Rotá el secreto primero.** Borrarlo del historial no lo des-filtra.
2. Si el commit no fue pusheado, rehacé los commits sin el dato.
3. Si fue pusheado, avisá de inmediato y proponé la limpieza (reescritura de historial o rotación). No reescribas historial compartido sin una orden explícita.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Pone el mail de la persona como autor o contacto en un doc | Usar un rol o un alias público |
| Commitea `.env.local` | Agregarlo a `.gitignore` y usar el gestor de secretos |
| Pide una API key nueva | Reutilizar la que ya está configurada |
| Usa la cuenta del trabajo en un proyecto personal | Verificar la cuenta activa antes de operar |
| Documenta un plan que se contó en el chat | No documentarlo sin permiso |
| Guarda DNI o mail en claro para contar usuarios | Hash, o directamente no guardarlo |
| Baja un anexo con datos personales "por si sirve" | No descargarlo |
