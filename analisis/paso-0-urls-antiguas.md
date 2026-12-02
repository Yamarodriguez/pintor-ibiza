# Paso 0 — URLs de la web antigua de pintor-ibiza.com

Fecha: 1 de diciembre de 2026. Fuente: Wayback Machine (sitemaps de Yoast archivados el 13-07-2025, portada archivada el 13-12-2024 e índice CDX).

## Estado del dominio (comprobado por RDAP de Verisign)

- Registrado el 08-12-2024 en OVH. **Caduca el 08-12-2026 (dentro de 7 días).**
- El hosting (OVH) responde `503 Service Temporarily Unavailable`: la web está caída, pero el DNS sigue apuntando a OVH.

## Qué se ha podido recuperar

- WordPress + Elementor + Yoast, con contenido en francés por defecto (entrada «Bonjour tout le monde», categoría «non-classe»).
- 19 páginas en el sitemap. De la Wayback Machine solo está guardado el HTML de la portada: de las otras 18 no hay título ni H1 archivados (solo URL, fecha y fotos).
- Portada: título «PINTOR IBIZA - Pintor en Ibiza - PINTORES - Pintor Eivissa», H1 «PINTOR IBIZA - Eivissa».
- 18 de las 19 URLs coinciden exactamente con páginas de Valencia (la web se montó a partir de la misma).
- 85 rutas de imagen indexadas o archivadas: 68 existen con la misma ruta en las fotos de Valencia; 17 no.

## Tabla de páginas: URL antigua → URL nueva

| URL antigua | Última modif. | URL nueva | Acción |
|---|---|---|---|
| `/` | 2024-12-24 | `/` | Se conserva |
| `/empresa/` | 2024-12-13 | `/empresa/` | Se conserva |
| `/presupuesto/` | 2024-12-13 | `/presupuesto/` | Se conserva |
| `/contacto/` | 2024-12-13 | `/contacto/` | Se conserva |
| `/precio/` | 2024-12-13 | `/precio/` | Se conserva |
| `/baratos/` | 2024-12-17 | `/baratos/` | Se conserva |
| `/economicos/` | 2024-12-12 | `/baratos/` | **301** (igual que en Valencia: misma intención de búsqueda) — *a decidir* |
| `/servicios-pintura/` | 2024-12-13 | `/servicios-pintura/` | Se conserva (madre de servicios) |
| `/pintores-de-fachadas/` | 2024-12-12 | `/pintores-de-fachadas/` | Se conserva |
| `/pintor-de-brocha-gorda/` | 2024-12-12 | `/pintor-de-brocha-gorda/` | Se conserva |
| `/pintor-muebles/` | 2024-12-18 | `/pintor-muebles/` | Se conserva |
| `/pintores-industriales/` | 2024-12-18 | `/pintores-industriales/` | Se conserva |
| `/pintor-piso/` | 2024-12-18 | `/pintor-piso/` | Se conserva |
| `/pintor-mural/` | 2024-12-18 | `/pintor-mural/` | Se conserva |
| `/pintores-de-interiores/` | 2024-12-18 | `/pintores-de-interiores/` | Se conserva |
| `/pintor-de-paredes-y-techos/` | 2024-12-18 | `/pintor-de-paredes-y-techos/` | Se conserva |
| `/pintor-piscinas/` | 2024-12-19 | `/pintor-piscinas/` | Se conserva |
| `/casas/` | 2024-12-19 | `/casas/` | Se conserva (en Valencia es `/casa/`; en Ibiza manda la del sitemap) |
| `/tienda-pinturas/` | 2024-12-17 | `/tienda-pinturas/` | Se conserva (existe también en Valencia) |
| `/casa/` | (enlazada desde la portada, no en el sitemap) | `/casas/` | 301 |
| `/bonjour-tout-le-monde/` | 2024-12-12 | `/` | 301 (entrada de ejemplo de WordPress) |
| `/category/non-classe/` | 2024-12-12 | `/` | 301 |
| `/feed/`, `/comments/feed/` | — | `/` | 301 |
| `/sitemap_index.xml`, `/page-sitemap.xml`, `/post-sitemap.xml`, `/category-sitemap.xml` | — | `/sitemap.xml` | 301 |
| `/wp-json/*`, `/wp-admin/*`, `/wp-login.php` | — | `/` | 301 |

## Imágenes indexadas

- **68 rutas `/wp-content/uploads/...` existen ya con la misma ruta en Valencia** (son las mismas fotos): se recrean tal cual, incluidas las miniaturas archivadas (`-150x150`, `-300x300`, `-768x768`, `-1024x…`, `-1536x…`).
- **17 rutas no existen en Valencia** y se crean con la foto de Valencia que mejor encaje:

| Ruta antigua | Foto de Valencia propuesta |
|---|---|
| `2023/11/Precio-pintor.jpg` | foto de cabecera de `/precio/` de Valencia |
| `2023/12/pintor-fachada.png` | `2023/11/pintores-de-fachadas.jpg` |
| `2023/12/servicios-de-pinturas.jpg` | `2023/12/servicios-de-pintura.jpg` |
| `2024/01/Pintor-baratos.jpg` | foto de cabecera de `/baratos/` de Valencia |
| `2024/01/Pintores-Economicos.jpg` | foto de cabecera de `/baratos/` de Valencia |
| `2024/12/pintor-ibiza.webp` | logo / foto de portada de Valencia |
| `2024/12/pintores-en-ibiza.jpg` (+150, +300) | foto de portada de Valencia |
| `2024/12/pintores-ibiza.jpg` (+150, +300) | `2023/11/Pintor.jpg` |
| `2024/12/pintor-pintores-150x150.webp`, `-300x300.webp` | `2023/11/Pintor.jpg` |
| `2024/12/pintor-presupuesto-ibiza.webp` | `2023/11/presupuesto-de-pintor.png` |
| `2024/12/pintor-contacto-ibiza.webp` | foto de cabecera de `/contacto/` de Valencia |
| `2024/12/tienda-de-pintura-ibiza.webp` | foto de cabecera de `/tienda-pinturas/` de Valencia |

Alternativa: `pintores-en-ibiza.jpg` y `pintores-ibiza.jpg` (y sus miniaturas) sí están guardadas en la Wayback Machine y se podrían recuperar las originales.

## Lo que no se ha podido recuperar

- Títulos, meta descripciones y H1 de las 18 páginas internas (no se archivaron). Un export de Search Console (páginas y consultas) lo cubriría en parte.
- La portada antigua tenía precios («pintar una casa de 60 m² 600 euros», etc.) y preguntas frecuentes genéricas: no se reutilizan (los precios se investigarán aparte).
