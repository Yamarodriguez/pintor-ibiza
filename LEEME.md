# pintor-ibiza.com — proyecto Astro

Web estática (Astro, sin JavaScript de cliente) hecha con el código de
`D:\web\pintor-valencia\pintor-valencia` como plantilla. El contenido es propio de Ibiza.

## Documentos de trabajo (`analisis/`)

| Archivo | Qué es |
|---|---|
| `paso-0-urls-antiguas.md` | URLs de la web antigua (Wayback Machine) y qué pasa con cada una |
| `paso-1-estructura.md` | Estructura aprobada: 100 páginas, menú y zonas |
| `fuentes-zonas.md` | Población de municipios y localidades (INE e IBESTAT 2025) |
| `rutas-imagenes-antiguas.csv` | Las 85 rutas de imagen antiguas y de dónde sale cada una |
| `wayback/` | Sitemap, índice CDX y el logo original recuperados de la Wayback Machine |

## Scripts

| Comando | Qué hace |
|---|---|
| `python scripts/estructura.py` | Fuente única de la estructura. Regenera `site.json`, `menu.json` y `zonas.json` y crea el esqueleto de las páginas que falten. **Nunca sobrescribe una página existente.** |
| `python scripts/rutas-antiguas.py` | Recrea las 85 rutas `/wp-content/uploads/...` de la web antigua |
| `python scripts/tanda.py analisis/tandas/tanda-N.txt` | Vuelca una tanda de textos a las páginas (formato explicado en el propio script). No deja pasar nombres de Valencia ni títulos o descripciones largos |
| `python scripts/parecido.py` | Control de parecido: ningún par de páginas por encima del 4 %, sin preguntas, títulos ni descripciones repetidos |
| `npm run build` | Compila en `dist/` y, solo en producción de Netlify, avisa por IndexNow |
| `node scripts/revisar-dist.mjs` | Revisa `dist/`: enlaces e imágenes rotos, un H1 por página, title, description, canonical, JSON-LD y sitemap |
| `python scripts/antes-de-publicar.py` | **Lista de bloqueos antes de publicar**: PENDIENTE, precios sin aprobar, formulario sin clave, fotos, parecido y revisión de dist |
| `python scripts/inventario-fotos.py` | Inventario por md5 de las fotos de Valencia (`analisis/fotos/`) |
| `python scripts/fotos.py` | Convierte a WebP con nombre de Ibiza las fotos propias elegidas, escribe sus alt por página en `src/data/fotos.json`, la cabecera de la portada en `heroes.json` y `analisis/fotos-valencia-a-ibiza.csv` |

## Datos

- `src/data/site.json`: negocio, formulario y navegación completa (schema, migas, llms.txt). Los campos `PENDIENTE` no se publican.
- `src/data/menu.json`: menú visible y pie.
- `src/data/zonas.json`: municipios (con fachadas, pladur y escayola) y localidades (solo pintores).
- `src/data/precios.json`: no se publica nada hasta `"aprobado": true`.
- `src/data/heroes.json`: foto de cabecera y alt de cada página.

Las páginas con `"estado": "ESQUELETO"` aún no tienen texto.

## Textos y fuentes

- Los textos de las 98 páginas están en `analisis/tandas/` (20 tandas). Para cambiar un texto, se edita la tanda y se vuelve a ejecutar `tanda.py`.
- Los datos de cada lugar salen de `analisis/fuentes-zonas*.md`, la normativa de obras de `analisis/normativa-obras-verano.md` y los precios de `analisis/precios-ibiza.md`. Solo se publica lo que tiene fuente.
- Bloques que se pintan desde los datos con un marcador en el texto: `<!--precios:grupo-->`, `<!--foto:F003-->`, `<!--bloque:servicios-->` y `<!--bloque:zonas-->` (ver `src/utils/bloques.js`).

## Ojo con Google Analytics

La web no pone cookies ni lleva JavaScript de cliente. Si se rellena `analytics.google`, Analytics instalará cookies y hará falta pedir consentimiento antes (art. 22.2 LSSI) y actualizar la política de cookies.

## Despliegue en Netlify

- Repositorio: https://github.com/Yamarodriguez/pintor-ibiza (rama `main`). Netlify lee `netlify.toml`: `npm run build`, carpeta `dist`, Node 22. No hay que cambiar nada en su panel.
- **La URL temporal no se indexa:** la edge function `netlify/edge-functions/noindex-netlify-app.js` añade `X-Robots-Tag: noindex, nofollow` solo en `*.netlify.app`. El dominio propio no la recibe, así que no hay que quitarla al apuntarlo.
- **Antes de apuntar el dominio:** `python scripts/antes-de-publicar.py` sin bloqueos y revisión en la URL temporal. El dominio y el DNS no se tocan sin permiso del propietario.
