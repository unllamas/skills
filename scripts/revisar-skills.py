"""Revisa que cada skill cumpla las reglas de AGENTS.md.

- Frontmatter en YAML válido, con `name` igual al nombre de la carpeta.
- `description` de 300 caracteres como máximo, con «Usar cuando…» y sin
  referencias a otras skills.
- Esqueleto: Postura, Reglas duras y Errores típicos del agente, en ese orden,
  con Errores típicos al final.
"""
import glob
import os
import re
import sys

import yaml

LARGO_MAXIMO = 300
errores = []
carpetas = sorted(glob.glob("skills/*/SKILL.md"))
nombres = {os.path.basename(os.path.dirname(p)) for p in carpetas}

for ruta in carpetas:
    carpeta = os.path.basename(os.path.dirname(ruta))
    texto = open(ruta, encoding="utf-8").read()
    frontmatter = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if not frontmatter:
        errores.append(f"{ruta}: falta el frontmatter")
        continue
    try:
        campos = yaml.safe_load(frontmatter.group(1)) or {}
    except yaml.YAMLError as error:
        errores.append(f"{ruta}: el frontmatter no es YAML válido ({error.problem})")
        continue
    nombre, descripcion = str(campos.get("name", "")), str(campos.get("description", ""))

    if nombre != carpeta:
        errores.append(f"{ruta}: name «{nombre}» no coincide con la carpeta")
    if len(descripcion) > LARGO_MAXIMO:
        errores.append(f"{ruta}: description de {len(descripcion)} caracteres (máximo {LARGO_MAXIMO})")
    oraciones = re.split(r"(?<=\.) (?=Usar )", descripcion)
    if len(oraciones) != 2 or not oraciones[1].startswith("Usar cuando "):
        errores.append(f"{ruta}: la description no sigue el molde «qué hace. Usar cuando…»")
    otras = [n for n in nombres if n != carpeta and n in descripcion]
    if otras:
        errores.append(f"{ruta}: la description menciona otras skills ({', '.join(otras)}); van en el cuerpo")

    sin_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    secciones = re.findall(r"(?m)^## (.+)$", sin_codigo)
    if secciones[:2] != ["Postura", "Reglas duras"] or not secciones or secciones[-1] != "Errores típicos del agente":
        errores.append(f"{ruta}: el esqueleto es {' > '.join(secciones)}")

for error in errores:
    print(error)
print(f"{len(carpetas)} skills revisadas, {len(errores)} problemas")
sys.exit(1 if errores else 0)
