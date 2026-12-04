# Estudio SEO de pintor-ibiza.com con otras skills — 4-12-2026

Segunda pasada sobre la web, después de la auditoría con el método del máster (`AUDITORIA-SEO-MASTER-2026-12-04.md`). Aquí solo va **lo que añaden las otras skills** y **dónde no están de acuerdo** con las auditorías anteriores. No se repite lo ya medido.

| Skill | Qué mira | Qué se ha hecho |
|---|---|---|
| `technical-seo-code-audit` | El código fuente: dónde nace cada problema (`archivo:línea`) | Lectura de `Base.astro`, `[...slug].astro`, `sitemap.xml.js`, `negocio.js`, `Header.astro`, `404.astro`, la edge function y `_redirects` |
| `seo-audit` (web publicada) | Muestra de 10 páginas reales por plantilla | Descarga de 10 páginas de `pintor-ibiza.com`, robots y sitemap |
| `seo-programmatic` | Las familias de páginas generadas a escala (zonas y servicio + zona) | Matriz de familias, parecido entre hermanas y condiciones para publicar o retirar |
| `seo-local` | La entidad (empresa), el NAP, las fichas y las páginas de zona | Inventario de la entidad y paridad entre web, schema y fichas |
| `marketing:seo-audit` | Huecos de contenido y comparación con la competencia | Sitemaps de 5 competidores y tabla de oportunidades |
| `searchfit-seo:seo-audit` | Lista general: head, imágenes, enlaces, móvil y accesibilidad | Recuento de enlaces por página, tamaños de letra y contraste |

**Límites, iguales que en la auditoría del máster:**
- Sin volúmenes de búsqueda: no hay Keyword Planner y Ahrefs sigue sin autorizar.
- Sin SERP de Google.
- Sin Search Console.
- La competencia se ha medido solo por sus sitemaps públicos.

---

## 1. Resumen: qué cambia respecto a la auditoría del máster

1. **Los `[PENDIENTE: …]` se arreglan mejor en el código que con `noindex`.**
   - La skill de páginas programáticas separa dos decisiones: si una página está lista para el lector y si se indexa.
   - Que una página esté incompleta no justifica por sí solo un `noindex`.
   - La solución más limpia es **que la build no pinte las frases con PENDIENTE**: en el HTML ni en el JSON-LD. Hoy salen por dos sitios del código (ver 2.1).
   - El `noindex` queda para el propietario, si lo prefiere.
2. **El title igual al H1 y el número de palabras no son problemas para Google.**
   - La skill de auditoría de la web los trata como mitos.
   - La tarea A5 del máster (32 titles iguales al H1) baja a **mejora opcional de CTR**, no a corrección.
3. **No hay ningún teléfono en la web.** En las 10 páginas de muestra hay 0 enlaces `tel:`. La única forma de contactar es el formulario. Para un servicio local, la tarea principal del usuario («llamar a un pintor») no se puede completar.
4. **El nombre «Pintor Ibiza» es también la keyword.** En la Ficha de Google, poner un nombre que no es el real del negocio va contra las normas y es motivo de suspensión. El nombre de la ficha y del schema tiene que ser el que figura en facturas y rótulos.
5. **El primer competidor (pintoresenibiza.es) tiene 72 páginas de servicio y un blog de precios.** Su huella es parecida a la nuestra en zonas, pero va mucho más allá en microcemento, cubiertas y reformas. Ver 6.
6. **Las páginas de zona no son duplicados.** Entre páginas hermanas comparten entre un 3 % y un 12 % del texto. El riesgo no es de copia, sino de **utilidad y demanda** (ver 4).

---

## 2. Código: dónde nace cada problema (`technical-seo-code-audit`)

Ordenados por impacto en la indexación.

### 2.1 Los PENDIENTE salen en el HTML y en el schema — impacto alto

- **Dónde:**
  - `src/pages/[...slug].astro:37-51`: el HTML de cada JSON se pinta tal cual (`<Fragment set:html={html} />`), sin filtrar los marcadores.
  - `src/layouts/Base.astro:142-151`: `FAQPage` mete `f.respuesta` sin pasar por `puesta()`. Así es como sale «PENDIENTE: confirmar si trabajáis en Formentera» en el JSON-LD de `/zonas/`.
- **Evidencia:** 18 JSON de `src/content/pages/` contienen «PENDIENTE»: los 14 con texto visible y las 4 legales. **En la web publicada:**
  - `/contacto/` tiene 3 apariciones;
  - `/empresa/` tiene 3;
  - `/zonas/` y `/lacados/` también los tienen.
- **Nivel:** observado en el código y en el dominio.
- **Cambio propuesto:**
  - en `aplicarBloques()` (o justo antes de pintar), quitar los `[PENDIENTE: …]` y la frase que los contiene;
  - en `Base.astro`, filtrar del `FAQPage` las preguntas cuya respuesta empiece por o contenga «PENDIENTE».
  - `scripts/antes-de-publicar.py` ya los detecta, pero no se ejecuta en Netlify.
  - Opcional: que la build falle si `process.env.CONTEXT === 'production'` y queda algún PENDIENTE. Netlify define `CONTEXT`. Ojo: eso bloquearía todos los despliegues hasta resolverlos.

### 2.2 `priceRange` sale de los precios de mercado — impacto medio

- **Dónde:** `src/layouts/Base.astro:78-79`

  ```js
  /* Solo cuando el propietario haya aprobado la tabla de precios. */
  ...(PRECIOS?.vivienda?.[0]?.rango ? { priceRange: PRECIOS.vivienda[0].rango } : {}),
  ```

- **Qué pasa:** «aprobado» significaba «se pueden publicar como precios orientativos de mercado», no «son los precios de la empresa». El schema de `HousePainter` los presenta como el rango de precios del negocio (8–15 €/m²).
- **Cambio propuesto:** condicionar `priceRange` a un campo nuevo, por ejemplo `precios.propios === true`, que solo se activa si el propietario confirma que son sus precios.

### 2.3 Redirecciones de `www` en dos saltos — impacto bajo

- **Dónde:** `public/_redirects`. No hay ninguna regla de host.
- **Evidencia:** `http://www.pintor-ibiza.com/pintor-piso/` → 301 a `https://www.pintor-ibiza.com/pintor-piso/` → 301 a `https://pintor-ibiza.com/pintor-piso/`.
- **Cambio propuesto:** al principio de `_redirects`:

  ```
  http://www.pintor-ibiza.com/*   https://pintor-ibiza.com/:splat   301!
  https://www.pintor-ibiza.com/*  https://pintor-ibiza.com/:splat   301!
  ```

- **Comprobar después del despliegue:** `curl -sI http://www.pintor-ibiza.com/pintor-piso/` tiene que dar un solo 301.

### 2.4 El logo compite con la imagen principal — impacto bajo

- **Dónde:** `src/components/Header.astro:28-29`

  ```
  width="500" height="500" fetchpriority="high"
  ```

- **Qué pasa:** el CSS lo muestra a 52 px de alto. Hay dos imágenes con prioridad alta por página.
- **Cambio propuesto:** quitar `fetchpriority` y medidas de 104 × 104 (o la proporción real).

### 2.5 `lastmod` solo cambia con el JSON de la página — impacto bajo

- **Dónde:** `src/utils/negocio.js:92`. Usa `git log … -- src/content/pages`.
- **Qué pasa:** cuando cambia un dato compartido que se ve en la página, `<lastmod>` y `dateModified` no se mueven. Por ejemplo:
  - `precios.json` (tablas en `/precio/`, la portada…);
  - `zonas.json`;
  - `bloques.js`.
- **Cambio propuesto:** incluir en el `git log` los archivos de datos que pintan contenido y asignar su fecha a las páginas que los usan, o al menos a las que llevan el marcador `<!--precios:…-->`.

### 2.6 La edge function se ejecuta en todas las peticiones — impacto bajo

- **Dónde:** `netlify/edge-functions/noindex-netlify-app.js:14`

  ```js
  export const config = { path: '/*' };
  ```

- **Qué pasa:** corre también en el dominio propio, en cada imagen y en cada CSS, aunque allí no hace nada.
- **Cambio propuesto:** añadir `excludedPath: ['/_astro/*', '/img/*', '/wp-content/*']`.

### 2.7 Lo que el código hace bien (sin cambios)

- `site` está definido en `astro.config.mjs`, con `trailingSlash: 'always'`: canonical y sitemap absolutos y coherentes.
- Los `noindex` salen solo de `pagina.noindex` (`Base.astro:171-173`), y el sitemap los excluye (`sitemap.xml.js:12`).
- No hay ningún `noindex` que dependa de variables de entorno, salvo la cabecera de `*.netlify.app`, que es correcta.
- `404.astro` → Netlify responde con un 404 real.
- Todo el contenido y el JSON-LD están en el HTML del servidor, sin JavaScript de cliente.
- Las páginas pesan entre 16 y 45 KB, muy lejos del límite de 2 MB que lee Googlebot.

---

## 3. Web publicada: muestra de 10 páginas (`seo-audit`)

**Muestra:** portada, `/pintor-piso/`, `/pladur/`, `/precio/`, `/contacto/`, `/empresa/`, `/ibiza-ciudad/`, `/cala-tarida/`, `/escayolista-sant-jordi/` y `/fachadas-sant-josep/`.

| Comprobación | Resultado |
|---|---|
| Estado HTTP | 200 en las 10 |
| Robots | `index, follow, max-image-preview:large` en las 10 |
| JSON-LD | Se lee sin errores en las 10. `HousePainter`, `BreadcrumbList`, `WebPage` y `FAQPage`, más `Service` en las de servicio y zona |
| **PENDIENTE visible** | **`/contacto/` (3) y `/empresa/` (3)**. Las otras 8, ninguno |
| **Enlace de teléfono (`tel:`) o WhatsApp** | **0 en las 10** |
| Formulario | Portada y `/contacto/` (y `/presupuesto/`, fuera de la muestra) |
| Tiempo de respuesta medido desde aquí | De 0,39 a 0,57 s por página. Son datos de laboratorio, no de usuarios reales |
| Texto compartido entre páginas hermanas (secuencias de 5 palabras) | Cala Tarida y Es Cubells, 12 %. Pladur en Jesús y en Sant Jordi, 4 %. Escayola en Jesús y en Sant Jordi, 3 %. Fachadas en Sant Josep y Santa Eulalia, 5 %. Rejas y barandillas, 3 % |

**Lo que esta skill no considera problema y la auditoría del máster sí:**
- el title igual al H1;
- los titles cortos;
- el número de palabras;
- el número de H1.

Google no los usa como factores. Se quedan como **mejoras de CTR opcionales**, por detrás de todo lo demás.

**Lo que falta comprobar y solo se ve con acceso:**
- canónica elegida por Google y estado de indexación: Inspeccionar URL en Search Console;
- Core Web Vitals de usuarios reales: aún no hay datos de campo.

---

## 4. Páginas a escala: zonas y servicio + zona (`seo-programmatic`)

### 4.1 Familias de páginas

| Familia | Páginas | Qué resuelve al lector | De dónde salen los datos | Diferencia con sus hermanas | ¿Lista para el lector? | ¿Indexable hoy? |
|---|---:|---|---|---|---|---|
| Municipios | 5 | «¿Trabajáis en mi municipio? ¿Qué tipo de casas hay?» | INE e IBESTAT 2025 y `fuentes-zonas*.md` | Alta | Lista | Sí |
| Localidades | 28 | Lo mismo, a escala de pueblo o urbanización | Población (IBESTAT) y patrimonio con fuente | 88 % de texto distinto en el par medido (Cala Tarida y Es Cubells) | Lista, salvo que falta confirmar que trabajáis en todas | Sí |
| Fachadas por municipio | 5 | Fachadas en mi municipio (normativa, salitre, cal) | Normativa del BOIB solo en Eivissa | Alta | Lista | Sí |
| Pladur por zona | 11 | «¿Hacéis pladur en mi zona?» | Tipos de vivienda de cada zona | 96 % distinto en el par medido | **A revisar**: `/pladur-san-antonio/` y `/pladur-playa-den-bossa/` tienen PENDIENTE | Sí |
| Escayola por zona | 11 | «¿Hacéis escayola en mi zona?» | Igual | 97 % distinto en el par medido | A revisar (ver 4.2) | Sí |

### 4.2 Lo que hay que revisar en el contenido

- **Afirmaciones locales sin fuente aparente.** Algunas frases presentan como hecho local lo que es una generalización. Por ejemplo:
  - «En los pisos de Jesús es frecuente encontrar techos de escayola con grietas en las juntas» (`/escayolista-jesus/`);
  - «Aire húmedo de las salinas» (`/escayolista-sant-jordi/`).
- No son falsas a la vista, pero **la regla del propietario es publicar solo datos de lugares con fuente**.
- Propuesta: repasar las 22 páginas de pladur y escayola por zona y dejar:
  - los hechos con fuente (patrimonio, población, tipo de urbanización documentado);
  - el resto, como consejo general sin atarlo a la localidad.
- **La pregunta clave que no está resuelta:** ¿el propietario hace pladur y escayola en esas 11 zonas, y pintura en las 28 localidades? Si no las atiende, la página promete un servicio que no existe. Es justo lo que Google llama *doorway page*.

### 4.3 Condiciones para publicar, mantener o retirar (propuesta para aprobar)

Cada página local se mantiene indexable solo si cumple todo esto:
1. **El propietario confirma que da ese servicio en esa zona.** Es requisito previo.
2. Tiene al menos dos hechos del lugar con fuente enlazada o anotada en `fuentes-zonas*.md`.
3. No tiene ningún PENDIENTE.
4. A las 12 semanas de indexar tiene impresiones en Search Console. Con 0 impresiones, se fusiona en su municipio o en su servicio con una 301.

**Qué hay que tocar cuando se fusiona una página:**
- `public/_redirects` (301);
- `zonas.json` y `estructura.py` (quitar la familia de esa zona);
- `HubZonas.astro` y los bloques «otras zonas», que salen de `zonas.json`;
- el sitemap, que se regenera solo desde los JSON;
- `llms.txt` y `llms-full.txt`, si listan la página;
- el JSON de la página (borrar o marcar).
- Después, verificar el conjunto completo con `node scripts/revisar-dist.mjs` y `python scripts/parecido.py`.

**Vuelta atrás:** quitar la 301 y restaurar el JSON desde git. La URL vuelve a responder 200 en el siguiente despliegue.

---

## 5. Entidad local (`seo-local`)

### 5.1 Ficha de la entidad

| Campo | Web | Schema | Ficha de Google | Bing Places / Apple |
|---|---|---|---|---|
| Nombre oficial | «Pintor Ibiza» (marca provisional) | `name: "Pintor Ibiza"` | No existe | No existe |
| Tipo | Empresa con zona de servicio (sin local abierto al público) | `HousePainter` | — | — |
| Dirección | No se muestra | Solo región y país | — | — |
| Teléfono | **No hay** | No hay | — | — |
| Horario | No hay | No hay | — | — |
| Zona de servicio | Isla de Ibiza, 5 municipios | `areaServed` correcto (isla, municipio, localidad) | — | — |
| Web | pintor-ibiza.com | Sí | — | — |
| Reseñas | No | No (bien: no se inventan) | — | — |

### 5.2 Hallazgos

- **Nombre y keyword.**
  - Si el negocio no se llama de verdad «Pintor Ibiza», la Ficha de Google tiene que llevar su nombre real.
  - El schema y la web tienen que usar ese mismo nombre.
  - Meter la keyword en el nombre de la ficha es motivo de suspensión.
- **Sin teléfono no hay paquete local útil.** La Ficha de Google pide teléfono o web para el contacto, y quien busca «pintor ibiza» en el móvil espera poder llamar.
  - Cuando haya teléfono en `site.json`, comprobar que sale como `<a href="tel:…">` en la cabecera.
- **Empresa con zona de servicio:**
  - si el propietario trabaja desde casa, en la Ficha de Google se oculta la dirección y se declara la zona de servicio;
  - el schema puede quedarse sin `streetAddress`;
  - lo que no se puede es dar a entender que hay oficinas en cada localidad. Hoy las páginas no lo hacen.
- **Citaciones:** pintorenibiza.es es un **directorio de pintores de Ibiza** con 8 fichas (sitemap `/pintores/`).
  - Es una citación local candidata. Hay que comprobar sus condiciones de alta antes de darla por buena.

---

## 6. Huecos de contenido y competencia (`marketing:seo-audit`)

### 6.1 Qué publica la competencia (según sus sitemaps, 4-12-2026)

| Web | Páginas | Blog | Páginas de zona | Rasgos |
|---|---:|---|---|---|
| pintoresenibiza.es (Pinturas Román) | 72 | 10 entradas | 6 o más (San Antonio Abad, Es Canar, Sant Llorenç, Talamanca, Santa Eulalia, Sant Rafel, Es Cubells…) | 12 páginas de microcemento, cubiertas y tejados, reformas de cocinas, baños, pisos y locales |
| pintorenibiza.es | 10 | No | No | **Directorio** de pintores (8 fichas) |
| pintoresenibiza.com | 4 | Prácticamente vacío | No | Web mínima |
| pinturaibiza.es | Sin sitemap accesible | — | — | — |
| gruporeimar.com | El sitemap lista una URL ajena de casino (`/wp-content/customize/pin-up-aviator-online/`) | — | — | Parece una web comprometida. Es solo una observación: no se actúa |
| **pintor-ibiza.com** | **110** | No | 60 | La más amplia en zonas, servicios con fuentes y schema |

### 6.2 Huecos frente a pintoresenibiza.es

Volumen pendiente en todos. Marcados con **(P)** los que necesitan que el propietario confirme que da el servicio.

| Tema | Formato | Prioridad | Nota |
|---|---|---|---|
| «Cuánto cuesta pintar un piso en Ibiza» y **precio por tamaño (70, 80, 90 y 100 m²)** | Ampliar `/precio/` con una tabla por superficie a partir de `precios.json` | Alta | Es la pregunta de precio más concreta. Ya tenemos los datos con fuente |
| Pintura al temple o plástica | Guía corta, enlazada a `/pintores-de-interiores/` | Media | Informacional, de consideración |
| Tipos de impermeabilizante (terraza, tejado, pared) | Ampliar `/impermeabilizaciones/` o guía | Media | Hay demanda de «impermeabilización ibiza» (autocompletado) |
| Microcemento por estancia (baños, cocinas, suelos, exteriores, piscinas) | Secciones dentro de `/microcemento/`, no 12 páginas | Media **(P)** | Para competir sin multiplicar páginas finas |
| Pintar terrazas y balcones | Sección en `/pintura-de-exteriores/` | Baja | Ya se toca en parte |
| Ventanas y carpintería de aluminio | Sección en `/pintura-barcos-carpinteria-exterior/` | Baja **(P)** | — |
| Pintar azulejos | Sección en `/pintar-bano/` | Baja **(P)** | — |
| Pintura ignífuga | Sección en `/pintores-industriales/` | Baja **(P)** | — |
| Reformas de baños y cocinas | Reenfocar `/remodelaciones-reformas-proyectos/` | Media **(P)** | Hay demanda («reformas baños ibiza») |
| Cubiertas, tejados y canalones | Nada, salvo que el propietario lo haga | — **(P)** | Fuera del oficio de pintor |

### 6.3 Oportunidades de keyword

La «puntuación» es cualitativa: señal de demanda (autocompletado) × encaje con el negocio × competencia observada. **No hay volumen ni dificultad medidos.**

| Keyword | Demanda que se ve | Competencia observada | Oportunidad | URL |
|---|---|---|---|---|
| pintor ibiza / pintores ibiza / pintores en ibiza | Sí | Alta (directorios y 5 webs) | Alta | `/` |
| empresa de pintores en ibiza | Sí | Media | Alta | `/` y `/empresa/` |
| pladur ibiza / empresas pladur ibiza | Sí | Empresas de pladur dedicadas | Alta | `/pladur/` |
| microcemento ibiza | Sí | Alta (Román, 12 páginas) | Media | `/microcemento/` |
| impermeabilización ibiza | Sí | Media | Alta | `/impermeabilizaciones/` |
| humedades ibiza | Sí | Media | Alta | `/tratamiento-humedades-moho/` |
| escayolista en ibiza | Sí | Baja | Alta | `/escayolista/` |
| mantenimiento villas ibiza | Sí | Empresas de mantenimiento integral | Media | `/mantenimiento-pintura-temporada/` |
| reformas baños ibiza | Sí | Alta (reformistas) | Media **(P)** | `/remodelaciones-reformas-proyectos/` |
| pintores en formentera | Sí | Desconocida | Media **(P)** | No hay página |
| cuánto cuesta pintar un piso en ibiza | Sin señal; la competencia la trabaja | Baja | Alta | `/precio/` |
| precio pintar piso 80 m2 ibiza | Sin señal; la competencia la trabaja | Baja | Media | `/precio/` |
| ibiza painters | Sí | Ninguna empresa | Media **(P: inglés)** | `/en/` |

---

## 7. Lista general (`searchfit-seo:seo-audit`)

| Comprobación | Estado | Detalle |
|---|---|---|
| Viewport, `lang="es"`, Open Graph (`og:title`, `og:description`, `og:image`, `og:url`) | Bien | En todas |
| `twitter:title` y `twitter:description` | Aviso menor | No están, pero X usa los de Open Graph. No hace falta |
| Alt y medidas de imagen; WebP | Bien | 0 sin alt y 0 sin medidas (auditoría del 2-12) |
| Páginas con más de 100 enlaces | Aviso | 3: la portada (162), `/servicios-pintura/` (156) y `/zonas/` (118). Son índices y es esperable, pero no conviene añadir más bloques globales |
| Tamaño de letra | Bien | El texto base mide 17 px (`--t-base: 1.0625rem`). `--t-xs` (13 px) se usa en 8 sitios: comprobar que no sea texto que haya que leer |
| Contraste | Bien | `#4c5375` sobre `#f6f8ff`: 7,1:1 (AA y AAA) |
| JavaScript de cliente | Bien | Ninguno |

**Puntuación en la escala de esa skill: 82/100 («buena, con margen»).** Lo que resta:
- PENDIENTE visibles e indexables (−6);
- sin teléfono ni NAP (−6);
- `priceRange` que no es de la empresa (−3);
- doble redirección de `www` (−1);
- 3 páginas con más de 100 enlaces (−2).

La skill de páginas programáticas desaconseja dar puntuaciones. Esta se da solo porque es el formato de `searchfit-seo` y solo sirve para comparar con una pasada futura.

---

## 8. Plan priorizado (sumando el del máster)

### A. Se puede hacer ya en el código (con tu visto bueno)

| # | Qué | Dónde | Sustituye o matiza |
|---|---|---|---|
| A1 | **No pintar las frases con `[PENDIENTE: …]`** en el HTML ni en el JSON-LD de FAQ | `[...slug].astro:37-51`, `bloques.js`, `Base.astro:142-151` | Sustituye al `noindex` propuesto en el máster |
| A2 | Quitar `priceRange` hasta que haya precios propios | `Base.astro:78-79` | Igual que el máster |
| A3 | Redirección de `www` en un solo salto | `public/_redirects` | Igual que el máster |
| A4 | **Tabla de precio por superficie de piso** (p. ej. 60, 80, 100 y 120 m²) desde `precios.json`, como `<table>` | `bloques.js`, tanda de `/precio/` | Nuevo (hueco frente a la competencia) |
| A5 | Desempatar las canibalizaciones posibles en los titles (interiores, cuánto cobra, suelos, puertas) | Tandas | Igual que el máster |
| A6 | Anchors descriptivos y migas con keyword. Un solo enlace por tarjeta | `enlaces.js`, `bloques.js`, `Migas.astro`, `Base.astro:110` | Igual que el máster |
| A7 | Logo sin `fetchpriority` y a su tamaño | `Header.astro:28-29` | Igual que el máster |
| A8 | `lastmod` que tenga en cuenta `precios.json` y `zonas.json` | `negocio.js:92` | Nuevo |
| A9 | La edge function, fuera de `/_astro/`, `/img/` y `/wp-content/` | `noindex-netlify-app.js:14` | Nuevo |
| A10 | Repasar las 22 páginas de pladur y escayola por zona: hechos locales solo con fuente | Tandas 18, 19, 22 y 23 | Nuevo |
| A11 | Titles distintos del H1 | Tandas | **Baja de prioridad**: solo CTR |

### B. Necesita datos o decisiones del propietario

| # | Qué | Por qué |
|---|---|---|
| B1 | **Renovar el dominio antes del 8-12-2026** | RDAP sigue sin dar la renovación |
| B2 | **Teléfono (y WhatsApp)** en `site.json` | Sin él, el usuario no puede llamar y la Ficha de Google queda coja |
| B3 | **Nombre real del negocio** para la Ficha de Google, el schema y la web | Si no es «Pintor Ibiza», usarlo en la ficha es motivo de suspensión |
| B4 | **¿En qué zonas dais cada servicio?** (pintura en las 28 localidades; pladur y escayola en las 11 zonas) | Es la condición previa para mantener indexadas las páginas locales |
| B5 | ¿Precios propios? Si sí, `precios.propios: true` y vuelve `priceRange` | Exactitud del schema |
| B6 | Servicios marcados con (P) en 6.2: microcemento por estancias, azulejos, aluminio, ignífuga, reformas, Formentera, inglés | Huecos frente a la competencia |
| B7 | Search Console y Bing con propiedad de dominio (TXT en el DNS de Netlify) | Sin ellos no se puede aplicar el criterio de las 12 semanas |
| B8 | Alta en el directorio pintorenibiza.es y en los ya citados (habitissimo, cronoshare, Páginas Amarillas, trustlocal, Bing Places, Apple Business Connect) con el mismo NAP | Citaciones locales |
| B9 | Autorizar Ahrefs (`/mcp`) o dar acceso al Keyword Planner | Volúmenes para validar todo lo marcado como «pendiente de volumen» |
