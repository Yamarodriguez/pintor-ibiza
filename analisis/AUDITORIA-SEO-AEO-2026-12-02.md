# Auditoría SEO + AEO de pintor-ibiza.com — 2-12-2026

Medida sobre la web compilada (117 páginas, 111 indexables) con `scripts/auditoria.py` (cifras por página en `auditoria-datos.json`) y sobre la versión publicada en `pintoribiza.netlify.app`. La competencia está en `ESTUDIO-SEO-PORTADA-2026-12-02.md`.

## 1. Resumen

**La parte técnica y de contenido está por encima de toda la competencia local.**

**Lo que falta para posicionar** no depende del código:
- el dominio apuntando a la web;
- los datos de empresa (nombre, teléfono, dirección);
- la Ficha de Google con reseñas;
- los precios.

Hasta que el dominio apunte a Netlify y se envíe el sitemap, Google no puede indexar nada: `pintor-ibiza.com` sigue dando error en OVH.

| Área | Estado | Nota |
|---|---|---|
| SEO técnico | Muy bien | 0 enlaces rotos, 1 H1 por página, canonical, sitemap con fechas, redirecciones de la web antigua |
| On-page | Bien | 3 títulos cortos y 1 sin «Ibiza»; resto correcto |
| Contenido | Bien | Texto propio en cada página, parecido máximo del 3 % |
| Datos estructurados | Bien, incompleto | Faltan teléfono, dirección, horario y reseñas en `HousePainter` |
| AEO (respuestas en Google) | Bien | 348 preguntas con `FAQPage`; falta la tabla de precios |
| GEO (respuestas en IA) | Bien | `llms.txt`, bots de IA permitidos; falta la entidad completa (nombre, teléfono, Ficha) |
| SEO local | **Insuficiente** | Sin Ficha de Google, sin teléfono, sin reseñas, sin directorios |
| Rendimiento | Muy bien | Sin JavaScript; portada de unos 480 KB en total |

## 2. SEO técnico (comprobado)

| Comprobación | Resultado |
|---|---|
| Enlaces e imágenes rotos | 0 en 117 páginas |
| H1 por página | 1 en todas |
| Canonical | Correcto en todas |
| Sitemap | 111 URLs, todas con `<lastmod>` real (fecha del último commit) |
| robots.txt | 15 bots de IA permitidos uno a uno, más `*` |
| Redirecciones de la web antigua | 301 correctos; las 85 rutas de imagen antiguas responden 200 |
| 404 | Página propia con estado 404 |
| HTTPS y cabeceras | HSTS, nosniff, X-Frame-Options y Referrer-Policy |
| URL temporal | `X-Robots-Tag: noindex` solo en `*.netlify.app` |
| IndexNow | Clave publicada; avisa en cada despliegue a producción |
| JavaScript de cliente | Ninguno |

**Problemas técnicos encontrados:**
- **`/tienda-pinturas/` no recibe ningún enlace desde el contenido**, solo desde el pie, y además tiene un PENDIENTE visible. O se completa con tiendas comprobadas, o mejor `noindex` hasta entonces.
- **15 páginas muestran el texto `[PENDIENTE: …]`.** A Google le parece contenido sin terminar. Se resuelve con tus respuestas.

## 3. On-page

| Métrica | Resultado |
|---|---|
| Títulos repetidos | 0 |
| Meta descripciones fuera de 110–160 caracteres | 0 |
| Títulos fuera de 30–60 caracteres | 3: `/contacto/` (25), `/empresa/` (28), `/escayolista-jesus/` (27). Son cortos y se pueden aprovechar |
| Títulos sin «Ibiza» | 1: `/fachadas-sant-joan-de-labritja/` |
| Palabras por página (mediana) | 363 (mínimo 263 en `/contacto/`) |
| H2 por página (mediana) | 7 |
| Imágenes sin alt o sin medidas | 0 |
| Palabras clave principales repetidas entre páginas | 0 |

**Posible canibalización:**
- **Portada y `/ibiza-ciudad/`:** la portada apunta a «pintor ibiza» y la de ciudad a «pintor Ibiza ciudad (Eivissa)». Está bien separado. Hay que vigilar en Search Console que Google no muestre la de ciudad para «pintor ibiza».
- **`/precio/`, `/cuanto-cobra-un-pintor/` y `/baratos/`:** tienen intenciones distintas (tabla, explicación y ahorro), pero las tres quedan flojas mientras no se publiquen precios.

**Enlaces internos:**
- Mediana de 9 enlaces de contenido por página.
- Las menos enlazadas desde el texto, sin contar menú y pie, son `/baratos/`, `/pintor-de-brocha-gorda/` y `/remodelaciones-reformas-proyectos/`.

## 4. Datos estructurados (schema.org)

| Tipo | Dónde |
|---|---|
| `HousePainter` (empresa) | Todas las páginas |
| `Service` con `areaServed` (municipio o localidad dentro de Ibiza e Illes Balears) | 101 páginas de servicio y zona |
| `BreadcrumbList` | Todas |
| `WebPage` con `dateModified` | Todas |
| `FAQPage` | 111 páginas, 348 preguntas |

**Lo que le falta a `HousePainter`, y depende de ti:**
- **Para empresa local:** `telephone`, dirección completa (`streetAddress` y `postalCode`), `openingHours` y `priceRange`. El precio se añade solo cuando se aprueben los precios.
- **Para que Google cruce la web con la Ficha y los directorios:** `sameAs`, con los enlaces a la Ficha de Google y a las redes, y `aggregateRating`, que solo se puede poner con reseñas reales verificables.

Ninguna web de la competencia usa `HousePainter` ni `FAQPage` en una empresa de pintura: esto ya es ventaja.

## 5. AEO: respuestas directas en Google

| Señal | Resultado |
|---|---|
| Primer párrafo tras cada H2 con respuesta corta (≤ 60 palabras) | 90 % |
| Respuestas de las preguntas frecuentes | Mediana de 19 palabras; ninguna supera 60 |
| Preguntas como H3 dentro de su desplegable | Sí, en las 111 páginas |
| Pasos numerados (`<ol>`) | En la portada |
| **Tablas de precios** | **0**: están preparadas, pero no se publican hasta que apruebes los precios |

**Lo que más falta para AEO:** las búsquedas con más intención de compra son «cuánto cuesta pintar un piso en Ibiza», «precio pintor Ibiza m²» o «cuánto cobra un pintor por hora en Ibiza». Hoy la web responde «pide presupuesto». En cuanto haya precios aprobados salen tablas en `/precio/`, en la portada, en `/baratos/` y en `/cuanto-cobra-un-pintor/`, y es el formato que Google y las IA citan.

## 6. GEO: respuestas en ChatGPT, Perplexity, Gemini…

| Señal | Resultado |
|---|---|
| `llms.txt` | 8 KB, con zonas y servicios enlazados |
| `llms-full.txt` | 103 KB con el texto de las páginas principales |
| Bots de IA en robots.txt | Permitidos (GPTBot, ClaudeBot, PerplexityBot, Google-Extended…) |
| Entidad en las primeras líneas | Qué (pintores) y dónde (Ibiza, 5 municipios) sí; **quién (nombre) y contacto no** |
| Datos citables con fuente | Normativa (BOIB), población (INE e IBESTAT) y patrimonio con enlace |

Una IA recomienda una empresa local cuando encuentra **el mismo nombre, teléfono y web** en la web, la Ficha de Google y los directorios. Sin esos datos, puede citar la web como fuente, pero difícilmente la recomendará como empresa.

## 7. Rendimiento

| Medida | Valor |
|---|---|
| HTML de la portada | 43 KB (mediana del sitio: 16 KB) |
| CSS total | 41 KB |
| Fuentes | 118 KB (Space Grotesk y Manrope variables) |
| Imágenes de la portada | 279 KB, la más pesada del sitio |
| JavaScript | 0 KB |

Es una web muy ligera. Margen de mejora:
- aligerar un poco la cabecera de la portada;
- recortar las fuentes a los caracteres del español, unos 60–70 KB menos.

## 8. Competencia: dónde ganamos y dónde no

- **Ganamos:**
  - precios con fuente, en cuanto se aprueben;
  - `HousePainter` y `FAQPage`;
  - 38 páginas de zona con texto propio (la competencia tiene 7 como mucho);
  - clima, cal y temporada turística;
  - `llms.txt`.
- **Perdemos:**
  - teléfono y WhatsApp a la vista (5 de 6 competidores los tienen);
  - nombre de empresa y años de experiencia;
  - reseñas de Google;
  - presencia en trustlocal, habitissimo, cronoshare y paginasamarillas, que posicionan arriba para «pintor ibiza».
- **Hueco libre:** el inglés. Ningún pintor posiciona en inglés en Ibiza.

## 9. Plan priorizado

### Puedo hacerlo ya, sin datos tuyos
1. Alargar los 3 títulos cortos y añadir «Ibiza» al de fachadas de Sant Joan.
2. Poner `/tienda-pinturas/` en `noindex` hasta tener tiendas comprobadas, o quitarla del pie.
3. Reforzar los enlaces internos a `/baratos/`, `/pintor-de-brocha-gorda/` y `/remodelaciones-reformas-proyectos/` desde páginas afines.
4. Recortar las fuentes a español y comprimir algo más la cabecera de la portada.

### Necesita tus datos (es lo que más mueve el posicionamiento)
1. **Renovar el dominio** y apuntarlo a Netlify. Sin esto, nada se indexa.
2. **Search Console y Bing Webmaster Tools:** verificar el dominio y enviar el sitemap.
3. **Ficha de Google:** categoría «Pintor», zona de servicio Ibiza, fotos y reseñas de clientes reales.
4. **Teléfono, WhatsApp, nombre comercial y dirección** en `site.json`. Salen solos en la cabecera, el pie y el schema.
5. **Precios aprobados:** tablas en 4 páginas y `priceRange` en el schema.
6. **Alta en directorios** con los mismos datos: trustlocal, habitissimo, cronoshare y Páginas Amarillas.
7. **Las respuestas a los 15 PENDIENTE.**
8. **Versión en inglés** de las páginas principales, si atendéis en inglés.

## 9 bis. Aplicado el 2-12-2026

- **Títulos:** los 3 cortos se han alargado y el de fachadas de Sant Joan ya lleva «Ibiza». Ya no queda ningún título fuera de 30–60 caracteres ni sin «Ibiza».
- **`/tienda-pinturas/`:** en `noindex` y fuera del pie hasta tener tiendas comprobadas. Quedan 110 páginas indexables.
- **Enlaces internos:**
  - `/baratos/` pasa de 1 a 3 enlaces desde el texto;
  - `/pintor-de-brocha-gorda/`, de 2 a 4;
  - `/remodelaciones-reformas-proyectos/`, de 2 a 5.
- **Imágenes de las tarjetas:** usan la variante de 600 px en vez de la de 1.024 px. La portada baja de unos 279 a unos 206 KB de imágenes.
- **Fuentes:** no hacía falta tocarlas. El navegador solo descarga la parte latina (unos 47 KB) gracias a `unicode-range`. Los 118 KB eran la suma de todos los archivos.

## 10. Cómo medir

Cuando el dominio esté apuntado y el sitemap enviado, mira en Search Console:
- **«Páginas indexadas»** debe acercarse a 111.
- **«Rendimiento» → consultas:** «pintor ibiza», «pintores ibiza», «pintores en ibiza» y «pintor eivissa».

Repetir la auditoría a las 4 y a las 12 semanas con `python scripts/auditoria.py` y comparar.
