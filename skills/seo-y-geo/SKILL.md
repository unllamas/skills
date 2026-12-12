---
name: seo-y-geo
description: SEO para buscadores y GEO para motores de IA en un sitio de contenido. Cubre título y descripción por página, JSON-LD, HTML prerenderizado legible sin JavaScript, imágenes para compartir, sitemap, robots.txt, llms.txt, enlaces internos en los dos sentidos, URLs pensadas y páginas privadas no indexables. Usar al crear una página o un tipo de entidad nuevo, al cambiar títulos o rutas, o cuando algo no aparece en Google o se ve mal al compartir.
---

# SEO y GEO

Esta skill hace UNA cosa: que cada página pública se pueda encontrar, citar y compartir bien.

## Postura

No es marketing de contenidos, sino la parte técnica que se rompe si nadie la cuida. Un buscador o un motor de IA solo ve lo que está en el HTML servido, lo que tiene links que lleguen y lo que dice ser cada página. Todo lo demás, para ellos, no existe.

## Reglas duras

1. **Cada página pública tiene título, descripción, imagen para compartir y JSON-LD propios**, armados con el dato real de esa página.
2. **El contenido está en el HTML servido**, legible sin ejecutar JavaScript.
3. **Las URLs son estables y se leen.** Si una cambia, la vieja redirige con un 301.
4. **Lo privado no se indexa**: `noindex` y fuera del sitemap.
5. **El build se corta** si una página sale con `undefined`, `NaN` o `null` en el título, la descripción o el contenido.
6. **Ninguna página queda sin links que lleguen a ella.**

## Cada página nueva

1. **Título**: hasta 60 caracteres, con la palabra que la gente busca primero.
2. **Descripción**: hasta 160 caracteres, armada con el dato real de esa página y no con un texto genérico.
3. **Imagen para compartir (OG)**: con la cifra o el título principal, de menos de 300 KB (algunos mensajeros no cargan más pesadas) y con `?v=<hash>` en la URL, para que se vuelva a pedir cuando cambia.
4. **JSON-LD** de schema.org según la entidad (`Person`, `Organization`, `Product`, `Article`, `Dataset`…), siempre con `BreadcrumbList`, y `FAQPage` si la página responde preguntas reales.
5. **Contenido en el HTML**: h1, resumen, datos y links dentro del HTML servido, legibles sin ejecutar JavaScript. Los robots de IA no esperan a que React monte.
6. **Canonical**, y `hreflang` si hay idiomas.
7. **Enlaces internos en los dos sentidos.** Si A enlaza a B, B enlaza a A cuando tiene sentido. Una página sin links que lleguen a ella no existe para el buscador.
8. **Su lugar en la navegación y en el buscador interno**, si es un tipo de entidad nuevo.

## URLs

- **Jerarquía que se lee**: `/categoria/entidad/subpagina`. La URL es el nombre completo de la entidad y no un id ni una combinación de cargo y nombre.
- **Estables.** Si una URL cambia, la vieja redirige con un 301.
- **Sin canibalizar.** Dos páginas (o dos subdominios) no compiten por la misma búsqueda.
- **El estado compartible en la URL**: tab, filtro o sección. Cada sección larga tiene su ancla.

## Lo que genera el build

- Un HTML por ruta, con meta, canonical, OG, Twitter Card, JSON-LD y el contenido.
- Un `404.html` con `noindex` que devuelve código 404.
- Un `sitemap.xml` con fechas de modificación reales, no la del build.
- Un `robots.txt` que permite a los buscadores y a los robots de IA que quieras.
- Un `llms.txt` con qué es el sitio, sus secciones principales y cómo citarlo.
- **Un control que corte el build** si una página sale con `undefined`, `NaN` o `null` en el título, la descripción o el contenido.

## Páginas privadas

Todo lo que requiere login, los paneles internos y los entornos de prueba van con `noindex` (meta o header `X-Robots-Tag`) y fuera del sitemap. Un entorno de prueba indexado compite con producción.

## Links salientes

Los links a sitios externos que no avalás llevan `rel="nofollow"` (o `ugc` si los generan usuarios). Las fuentes oficiales y las referencias que sí avalás quedan sin él.

## Verificar

```bash
# Después del build
grep -o '<title>[^<]*' dist/<ruta>.html
grep -c 'application/ld+json' dist/<ruta>.html
curl -sI https://<sitio>/<ruta> | grep -i x-robots-tag   # en páginas privadas
```

- **Al compartir**: los mensajeros guardan la previsualización vieja. Probá con `?v=1`, o refrescá en el depurador de la red social.
- **Datos estructurados**: pasalos por el validador de resultados enriquecidos.
- **Search Console**: cargá el sitemap y pedí indexación de las páginas nuevas importantes. No borres el archivo de verificación.

## Errores típicos del agente

| Lo que hace | Qué hacer |
|---|---|
| Mismo título en todas las páginas | Título propio con la palabra que se busca |
| Descripción genérica | Armada con el dato real de la página |
| Contenido solo después de hidratar | Contenido en el HTML servido |
| URL con id o con el cargo pegado al nombre | Jerarquía legible con el nombre completo |
| Panel interno indexado | `noindex` y fuera del sitemap |
| Imagen OG de 2 MB | Menos de 300 KB, con versión en la URL |
| Página nueva sin links que lleguen a ella | Enlaces internos en los dos sentidos |
| Sitemap con la fecha del build en todo | Fechas de modificación reales |
