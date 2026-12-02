# Prompt para crear pintor-ibiza.com

Cómo usarlo: crea la carpeta `D:\web\pintor-ibiza`, abre una sesión nueva de Claude Code en ella y pega todo lo que hay debajo de la línea. Antes, rellena lo que va entre [CORCHETES] (si no tienes un dato, déjalo tal cual: el prompt dice que no se invente).

---

Quiero rehacer mi web de pintor en Ibiza, **[DOMINIO, p. ej. pintor-ibiza.com]**. Estaba bien posicionada en Google, pero se me venció el hosting y se cayó. Quiero una web igual que la que ya tengo para Valencia, con las mismas características, pero adaptada a Ibiza: textos, zonas, nombres de las fotos, textos alternativos, schema, todo.

## Plantilla de partida

La web de Valencia está en `D:\web\pintor-valencia\pintor-valencia`. Léela entera antes de empezar (incluidos `LEEME.md`, `astro.config.mjs`, `netlify.toml`, `src/` y `analisis/`) y úsala como plantilla de **código y estructura**, no de contenido:

- Astro estático (misma versión), `output: 'static'`, `trailingSlash: 'always'`, `build.format: 'directory'`, `compressHTML`, y el mismo `cssTarget` de Vite (`safari13, chrome80, firefox78, edge88`) para que los móviles con Safari antiguo no vean la maqueta de escritorio.
- Sin JavaScript de cliente. Mismas fuentes (Manrope y Space Grotesk) y el mismo sistema de diseño en variables CSS de `src/styles/global.css`; cambia solo el color de marca si te lo pido.
- Contenido en `src/content/pages/*.json` (campos `titulo, url, slug, h1, entradilla, cta, hero, metaTitulo, metaDescripcion, focusKeyword, imagenPrincipal, faq, html`) y una sola ruta dinámica `[...slug].astro`.
- Mismos componentes: `Header` (megamenú por columnas), `Footer`, `Migas`, `ContactForm`, `HubZonas`, `OtrosServicios`, `EnlacesRelacionados`.
- Mismos datos: `src/data/site.json` (negocio, navegación completa para schema, migas y llms.txt), `src/data/menu.json` (menú visible y pie, aparte), `src/data/zonas.json` (zonas agrupadas), `src/data/heroes.json` (foto y alt de cabecera de cada página).
- Mismo SEO técnico: `title` y `meta description` por página, `canonical`, Open Graph, `twitter:card`, JSON-LD con `HousePainter` (con `areaServed` Ibiza / Illes Balears), `Service` en las páginas locales, `BreadcrumbList`, `WebPage` y `FAQPage`; preguntas frecuentes en acordeón `<details>`.
- Mismos archivos: `sitemap.xml`, `robots.txt` (con los bots de IA permitidos uno a uno), `llms.txt` y `llms-full.txt`, IndexNow en la build, `_redirects`, página `404` propia, `gracias` con `noindex`, favicons con la palabra clave en el nombre (`pintor-ibiza-favicon.ico`, `pintor-ibiza-favicon-96x96.png`, `pintor-ibiza-apple-touch-icon.png`).
- Formulario de presupuesto con web3forms que redirige a `/gracias/`, en la portada (después de los precios), en `/presupuesto/` y en `/contacto/`. El teléfono solo se muestra si está rellenado en `site.json`.
- Despliegue en Netlify con el mismo `netlify.toml` (Node 22, cabeceras de seguridad y caché larga para `/_astro/*` y las imágenes).
- Las 4 páginas legales (aviso legal, privacidad, cookies y condiciones) en `noindex` hasta que tengan los datos fiscales reales.

No copies nada de lo que sea solo de Valencia: precios, pueblos, barrios, clima, DANA, comarcas, preguntas frecuentes, IDs de Google Analytics, verificaciones de Search Console ni la clave de web3forms.

## Paso 0: recuperar la web antigua de Ibiza (antes de diseñar nada)

La web antigua tenía posiciones en Google; quiero conservar sus URLs.

1. Busca el dominio en la Wayback Machine (`web.archive.org/web/*/[DOMINIO]/*`) y saca la lista de todas las URLs que tenía, sus títulos, H1 y los nombres de sus imágenes.
2. Te paso también lo que tenga: [export de Search Console de páginas y consultas / copia de seguridad de WordPress (XML o carpeta uploads) / nada].
3. Con eso haz una tabla: URL antigua → URL nueva. **Se conservan las URLs antiguas tal cual** siempre que sea posible (incluidas las rutas `/wp-content/uploads/...` de las imágenes si estaban indexadas en Google Imágenes). Las que no sigan, con 301 en `_redirects` a la página más parecida. Ninguna URL antigua debe dar 404.
4. Si el dominio también está caducado o a punto, avísame antes de seguir.

Enséñame la tabla antes de pasar al paso 1.

## Paso 1: estructura de páginas

Las mismas familias que en Valencia, con las URLs antiguas de Ibiza donde existan:

- **Portada** (`/`): pintor en Ibiza, servicios, precios orientativos, formulario de presupuesto, zonas, preguntas frecuentes.
- **Empresa**, **Presupuesto**, **Contacto**, **Gracias**, **404**, las 4 legales.
- **Precios**: `/precio/`, `/cuanto-cobra-un-pintor/` y `/baratos/`.
- **Servicios**: `/servicios-pintura/` como madre y una página por servicio, los mismos que Valencia (pisos, casas y chalets, interiores, paredes y techos, particulares, baños, comunidades, fachadas, exteriores, empresas/locales/oficinas, industrial, suelos epoxi, gotelé y alisado, estucos y pintura decorativa, papel pintado, barnizado, lacados, humedades y moho, impermeabilizaciones, grietas, pladur, escayola, piscinas, muebles, rejas, puertas, portones, barandillas, suelos, molduras, murales, microcemento, pintura ecológica, diseño 3D, reformas) **más los propios de Ibiza**: encalado y cal en casas payesas, villas y casas de alquiler turístico, hoteles y apartamentos turísticos, barcos y carpintería exterior expuesta al salitre, y mantenimiento entre temporadas.
- **Zonas**: hub `/zonas/` agrupado por municipio y una página por localidad. Municipios: Eivissa (Dalt Vila, la Marina, Sa Penya, Ses Figueretes, Platja d'en Bossa, Talamanca, Es Viver…), Sant Josep de sa Talaia (Sant Jordi, Es Cubells, Sant Agustí, Cala de Bou, Cala Tarida…), Sant Antoni de Portmany (Sant Rafel, Santa Agnès…), Santa Eulària des Riu (Jesús, Puig d'en Valls, Santa Gertrudis, Sant Carles, Es Canar, Cala Llonga, Roca Llisa…) y Sant Joan de Labritja (Sant Miquel, Portinatx, Sant Llorenç…). [¿Formentera sí o no?]. Usa el nombre oficial en catalán en el texto y el castellano donde la gente lo busca así (Ibiza/Eivissa, San Antonio/Sant Antoni, Santa Eulalia/Santa Eulària): nombre buscado en H1 y título, el otro en el cuerpo.
- **Fachadas, pladur y escayola por zona**: solo para los 5 municipios y las localidades con volumen real (dímelo antes de crearlas), no para todas.

## Lección aprendida en Valencia (obligatorio)

En Valencia las páginas por pueblo nacieron casi iguales salvo el nombre (contenido escalado) y Google nos bajó. En Ibiza, desde el primer día:

- Cada página de zona y de servicio-zona tiene texto propio de verdad: tipo de vivienda de esa zona (casa payesa, villa, edificio de la Marina, apartamentos de Sant Antoni, urbanizaciones de Cala de Bou…), exposición al mar y al salitre, acceso y aparcamiento, comunidades de propietarios, y preguntas frecuentes distintas.
- Comprueba el parecido entre páginas con un script (como `scripts/reescribir-tanda.py` de Valencia) y que ningún par pase del 4 %. Ninguna FAQ ni meta descripción repetida.
- Los datos de cada lugar (habitantes, barrios, normativa) solo si los compruebas en una fuente; si no, no se ponen.
- **No inventes**: ni obras, ni clientes, ni reseñas, ni años de experiencia, ni plazos, ni garantías, ni formas de pago. Lo que dependa de mí, márcalo como `PENDIENTE` y pregúntamelo.
- Normativa de obras en temporada turística: hay ayuntamientos de Ibiza que limitan las obras ruidosas en verano en zonas turísticas. Investígalo en fuentes oficiales y menciónalo solo con lo que confirmes y su fuente.

## Fotos: las mismas de Valencia, renombradas para Ibiza

**Se usan todas las fotos de la web de Valencia.** Están en `D:\web\pintor-valencia\pintor-valencia\public\wp-content\uploads` (unas 508 originales, sin contar las miniaturas `-150x150`, `-300x300`, etc.). No hay que buscar ni generar fotos nuevas.

1. Haz primero un inventario: cada archivo, su `md5` y la página de Valencia donde sale (según `src/data/heroes.json` y el `html` de cada JSON). Ojo: muchas fotos son la misma imagen copiada con otro nombre (una sola sale repetida unas 80 veces); agrúpalas por `md5` y trátalas como una sola foto.
2. Copia las fotos originales al proyecto de Ibiza **con nombres nuevos de Ibiza**: palabra clave + lugar, en minúsculas, sin tildes y con guiones. No copies las miniaturas: las tallas las genera la build.
   - Las de pueblo de Valencia pasan a zonas de Ibiza, respetando la familia: `pintores-Albaida.jpg` → `pintores-sant-antoni-de-portmany.jpg`, `fachadas-torrent.jpg` → `fachadas-santa-eularia-des-riu.jpg`, `pladur-paterna.jpg` → `pladur-sant-josep-de-sa-talaia.jpg`, `escayolista-alzira.jpg` → `escayolista-eivissa.jpg`.
   - Las de servicio pasan con el lugar Ibiza: `pintar-bano.jpg` → `pintar-bano-ibiza.jpg`, `alisado-de-paredes.jpg` → `alisado-de-paredes-ibiza.jpg`, `Gotele.jpg` → `gotele-ibiza.jpg`, `lacados.jpg` → `lacados-ibiza.jpg`.
   - El logo y las de portada/empresa: `pintor-ibiza.jpg`, `pintores-ibiza.jpg`, `empresa-pintores-ibiza.jpg`.
   - En el nombre no puede quedar ningún nombre de Valencia ni de sus pueblos.
3. Hay más fotos que páginas de Ibiza. Repártelas para que **todas se usen al menos una vez** y no se repita la misma foto en muchas páginas: una de cabecera por página y el resto dentro de los textos de servicios y zonas (bajo el H2 correspondiente), sin pasar de 3–4 fotos por página.
4. Alt en castellano, natural, con la palabra clave de la página, describiendo **lo que se ve de verdad en la foto**: «Pintor de fachadas en Ibiza pintando con rodillo una fachada blanca». Mira cada foto antes de escribir su alt. No pongas en el alt que es una obra concreta en una calle o casa de Ibiza: la foto es nuestra, pero el trabajo se hizo en Valencia.
5. Formato: WebP con `width` y `height`, y `loading="lazy"` en todas menos la de cabecera. Si la web antigua de Ibiza tenía rutas de imagen indexadas (paso 0), crea esas mismas rutas con la foto de Valencia que mejor encaje, para que no den 404.
6. Guarda la correspondencia en `analisis/fotos-valencia-a-ibiza.csv` (archivo de Valencia, md5, nombre nuevo de Ibiza, página o páginas de Ibiza donde sale y alt). Al final dime qué fotos han quedado sin usar y por qué.

## Precios

Los precios de Ibiza son más altos que los de Valencia: no copies los de Valencia. Investiga precios de referencia de pintores en Ibiza (m² de interior, fachada, alisado, gotelé, pladur…) en fuentes que puedas citar, hazme una tabla con fuente de cada dato y no los publiques hasta que yo la apruebe. Siempre como «precios orientativos, IVA no incluido».

## Datos del negocio (rellenar)

- Nombre comercial: [NOMBRE]
- Teléfono / WhatsApp: [TELÉFONO]
- Email: [EMAIL]
- Dirección o zona base: [DIRECCIÓN O MUNICIPIO]
- Horario: [HORARIO]
- Ficha de Google Business: [ENLACE O «no tengo»]
- Idiomas en que atiendo: [castellano / inglés / alemán / italiano…]
- Servicios que SÍ hago y que NO hago: [LISTA]
- Datos fiscales para las legales: [RAZÓN SOCIAL, NIF, DIRECCIÓN]
- web3forms accessKey, Google Analytics y verificación de Search Console/Bing: [PENDIENTE o el valor]

[Opcional] Versión en inglés: en Ibiza buena parte de los clientes son extranjeros. Propónme si conviene una versión `/en/` con `hreflang`, solo para portada, servicios principales y contacto, sin traducir automáticamente las páginas de zona.

## Cómo trabajar

1. Paso 0 (recuperar URLs) → me enseñas la tabla.
2. Estructura de páginas, menú y zonas → me la enseñas antes de escribir textos.
3. Código copiado de la plantilla y adaptado; build sin errores (`npm run build`).
4. Textos por tandas de 5 páginas, con el control de parecido en cada tanda.
5. Comprobación en local con el navegador: menú, formulario, migas, 404, sitemap, robots, llms.txt, schema válido, móvil.
6. Repositorio git y despliegue en Netlify: bloquea la URL temporal `*.netlify.app` para que no se indexe, y no apuntes el dominio hasta que yo lo diga.
7. Tras publicar: enviar el sitemap en Search Console y Bing Webmaster Tools, IndexNow, y lista de lo que queda pendiente de mi parte (ficha de Google, reseñas).

No publiques, no hagas push y no cambies DNS sin preguntarme. Escribe todo en castellano de España.
