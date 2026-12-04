# Auditoría SEO con la metodología del Máster BIGSEO — 4-12-2026

Complementa la auditoría del 2-12-2026 (`AUDITORIA-SEO-AEO-2026-12-02.md`) y el estudio de la portada (`ESTUDIO-SEO-PORTADA-2026-12-02.md`). No repite lo que ya se midió allí (enlaces rotos, alt, medidas de imagen, longitud de las descripciones, parecido entre páginas, AEO, GEO, peso de la web). Se centra en lo que añade el método del máster:
- keyword research y arquitectura guiadas por la demanda;
- canibalizaciones;
- title frente a H1;
- anchors y profundidad del enlazado;
- un solo salto en las redirecciones;
- SEO local, link building y medición.

**Cómo se ha medido:**
- Compilación del código actual (`npm run build`, 117 páginas, 110 indexables) y rastreo propio de `dist/`: profundidad de clics, anchors, zona del enlace (menú, contenido o pie), title frente a H1, jerarquía de encabezados y enlaces repetidos.
- Cabeceras y redirecciones de la web publicada en `pintoribiza.netlify.app` y en `pintor-ibiza.com`.
- Registro del dominio en RDAP de Verisign.
- Autocompletado de Google (España, castellano) con 72 consultas.

**Límites:**
- **No hay volúmenes de búsqueda.** No hay acceso al Keyword Planner, y el conector de Ahrefs está instalado pero sin autorizar (se autoriza con `/mcp`). Donde falta el dato pone «pendiente de volumen».
- **No se ha mirado la SERP de Google en incógnito.** Las posibles canibalizaciones están marcadas como «a comprobar en la SERP».

---

## 0. Lo urgente: la web ya está en el dominio y se puede indexar

Ha cambiado desde el 2-12: **`pintor-ibiza.com` ya sirve la web de Netlify** y no lleva `noindex`.

| Comprobación (4-12-2026) | Resultado |
|---|---|
| `https://pintor-ibiza.com/` | 200, `robots: index, follow`, canonical propio |
| `sitemap.xml` en el dominio | 200, 110 URLs |
| DNS | Servidores de NS1 (DNS de Netlify) desde el 2-12-2026 |
| **Caducidad del dominio (RDAP)** | **Sigue siendo el 8-12-2026: no consta renovado** |
| Verificación de Search Console y Bing | No está (`PENDIENTE` en `site.json`) |
| **Textos `[PENDIENTE: …]` en el dominio** | **Visibles en 14 páginas**, como `/empresa/`, `/contacto/`, `/lacados/` y `/zonas/`. En `/zonas/` también salen dentro del JSON-LD de `FAQPage` |

**Qué significa:**
1. **Si el dominio no se renueva antes del 8-12, se pierde todo**, justo cuando Google empieza a descubrir la web.
2. **Google ya puede rastrear e indexar páginas que dicen «PENDIENTE».** La primera impresión de calidad cuenta: el máster lo trata como contenido sin terminar (*thin*). Hay que elegir entre:
   - (a) contestar ya las preguntas de `PREGUNTAS-PROPIETARIO.md`;
   - (b) poner en `noindex` esas 14 páginas, o quitar el marcador del HTML, hasta tenerlas. Ver A1.

---

## 1. Keyword research (método del máster)

### 1.1 Qué demanda se ve

El máster pide concatenar servicio × lugar × modificador y validar con datos. Sin el Planner, la única señal disponible es el autocompletado de Google. No da volumen, pero si una búsqueda aparece en el autocompletado es que tiene demanda; si no aparece, no se sabe.

| Grupo | El autocompletado sugiere | URL que lo capta |
|---|---|---|
| Marca y genéricas | «pintor ibiza», «pintores ibiza», «pintores en ibiza», «pintor en ibiza», **«empresa de pintores en ibiza»**, «empresa pintura ibiza», «empresas de pintura en ibiza» | `/` (y `/empresa/`) |
| Servicios con demanda propia | **«pladur ibiza»** (y «empresas pladur ibiza»), **«escayolista en ibiza»**, **«microcemento ibiza»**, **«impermeabilización ibiza»**, **«humedades ibiza»** | `/pladur/`, `/escayolista/`, `/microcemento/`, `/impermeabilizaciones/`, `/tratamiento-humedades-moho/` |
| Reformas | «reformas ibiza», «empresa reformas ibiza», **«reformas integrales ibiza»**, **«reformas baños ibiza»** | `/remodelaciones-reformas-proyectos/` (solo si de verdad las hacéis) |
| Mantenimiento | **«mantenimiento villas ibiza»** | `/mantenimiento-pintura-temporada/` y `/pintor-villas-alquiler-turistico/` |
| Fachadas | «fachadas ibiza», «fachadas casas ibiza» | `/pintores-de-fachadas/` |
| Tiendas | «tienda pintura ibiza», «pinturas ibiza» y nombres de tiendas | `/tienda-pinturas/` (hoy en `noindex`) |
| Formentera | **«pintor formentera», «pintores en formentera»** | No hay página |
| Inglés | «ibiza painters» | No hay versión en inglés |

**Sin ninguna sugerencia (pendiente de volumen):**
- todas las de **pintor + localidad o municipio**, como «pintor san antonio ibiza», «pintor sant josep», «pintor santa eulalia» o «pintor jesus ibiza»;
- todas las de **servicio + localidad**;
- las de **precio en Ibiza**: «precio pintor ibiza» y «cuanto cobra un pintor ibiza»;
- y además «pintar fachada ibiza», «pintar piso ibiza», «pintores baratos ibiza», «encalado ibiza», «pintor villas ibiza», «house painter ibiza» y «painting and decorating ibiza».

### 1.2 Keywords negativas y ruido en la SERP

El máster insiste en que **la SERP decide la intención**. El autocompletado avisa de tres fuentes de ruido:

- **«pintor ibiza» = también artistas.** Salen Gisbert, Kennedy, Pomar, Puget… La búsqueda principal es mixta: parte de quien la escribe busca arte.
  - La portada ya deja clara la intención de servicio («Presupuesto gratis», «pintores en Ibiza»).
  - En Search Console hay que separar estas consultas con una regex de exclusión (ver 8).
- **«trabajo pintor ibiza»:** intención de empleo. Es negativa.
- **«pintura ibiza» = coche (SEAT Ibiza)** y tiendas. No conviene atacar «pintura ibiza» a secas.
- **«painter ibiza» / «ibiza painting» = arte** (cuadros, *live painting*, *body painting*). En inglés, la keyword de servicio es «ibiza painters». Si se hace la versión en inglés, necesita **su propio keyword research**, no una traducción.

### 1.3 Estacionalidad

- No hay datos mensuales sin el Planner.
- **Hipótesis que hay que verificar:** en Ibiza la demanda se concentra antes de la temporada (de enero a abril) y al cerrarla (octubre y noviembre).
- Si se cumple, la web tiene que estar indexada y con la Ficha de Google activa **antes de enero**. Esto refuerza la urgencia del punto 0.

---

## 2. Arquitectura SEO

### 2.1 Árbol actual frente a la demanda

| Nivel | Páginas | Demanda que se ve |
|---|---|---|
| Home | 1 | Sí, la principal |
| Generales (empresa, precio, presupuesto, contacto, zonas, servicios) | 9 | «empresa de pintores en ibiza» sí; precio en Ibiza, sin señal |
| Servicios | 41 | 5 con señal clara: pladur, escayola, microcemento, impermeabilización y humedades. El resto, pendiente de volumen |
| Municipios | 5 | Sin señal |
| Localidades | 28 | Sin señal |
| Servicio + zona (fachadas 5, pladur 11, escayola 11) | 27 | Sin señal |

**El 55 % de las páginas indexables (60 de 110) son páginas locales sin demanda comprobada.**

El máster permite crear landings locales sin volumen «si hay intención clara y valor de negocio», pero con dos condiciones:
- **contenido propio de verdad;**
- **no ser *doorway pages*.**

El control de parecido (máximo 4 %) cubre la primera. Lo que el máster añade es **medir y consolidar**.

### 2.2 Recomendación sobre las páginas locales (estratégico)

- **No borrar nada ahora.** No hay datos para decidirlo y el contenido es propio.
- **Criterio de consolidación a las 12 semanas de indexar**, en Search Console → Rendimiento → Páginas:
  - una página de localidad o de servicio + zona con 0 impresiones se fusiona en su municipio o en su servicio con una 301;
  - la sección de esa localidad pasa a ser un H2 de la página que la recibe.
  - Las primeras candidatas, por población y por tipo, son:
    - Santa Agnès (422 habitantes), Buscastell, Sant Mateu y Cala de Sant Vicent;
    - las 6 de escayola y las 6 de pladur por localidad.
- **No crear más páginas de servicio + zona** hasta tener datos.

### 2.3 Canibalizaciones posibles (a comprobar en la SERP)

El máster: una intención = una URL. Estas parejas pueden compartir SERP:

| Pareja | Por qué se pisan | Acción en el código |
|---|---|---|
| `/pintores-de-interiores/` y `/pintor-de-paredes-y-techos/` | El title de interiores es «Pintores de interiores en Ibiza: **paredes y techos**» | Quitar «paredes y techos» del title de interiores. Interiores, como página general, enlaza a paredes y techos con anchor exacto. Si la SERP es la misma, fusionar con una 301 a interiores |
| `/precio/` y `/cuanto-cobra-un-pintor/` | Los dos titles llevan «m²». «precio pintor X» y «cuánto cobra un pintor X» suelen dar la misma SERP | `/precio/`: tabla por trabajo (m², piso, fachada). `/cuanto-cobra-un-pintor/`: hora y jornada. Quitar «m²» del title de cuánto cobra. Si la SERP es la misma, fusionar |
| `/pintar-suelo/` y `/suelos-epoxi-garajes/` | El title de suelos acaba en «…terrazas y **garajes**» | Quitar «garajes» del title de suelos y enlazar a epoxi |
| `/pintar-puerta/`, `/lacados/` («Lacado de **puertas** y muebles») y `/barnizado-de-madera/` («**puertas**, vigas y tarimas») | Tres páginas para «puertas» | `/pintar-puerta/` es la de puertas. Lacados se centra en el acabado lacado y barnizado en la madera vista, y las dos enlazan a puertas |
| `/pintura-de-exteriores/` y `/pintores-de-fachadas/` | Exteriores rankea por «fachadas» si no se diferencia | Ya está diferenciado (terrazas, muros, pérgolas). Vigilar en Search Console |
| `/pintor-de-brocha-gorda/` y `/` | «pintor de brocha gorda» = pintor de obra, la misma intención que la portada | Es una URL antigua y conviene mantenerla, pero que enlace a la portada con el anchor «pintor en Ibiza». Candidata a 301 si en Search Console compite con la portada |
| `/pintores-particulares/` | En España, «pintores particulares» suele buscar **un pintor autónomo**, no «pintores *para* particulares» | Mirar la SERP. Si salen anuncios de autónomos (milanuncios), reenfocar la página o dejarla como apoyo |

### 2.4 Huecos de la arquitectura (necesitan decisión del propietario)

- **Formentera:** tiene demanda en el autocompletado. Sería una página `/formentera/` solo si trabajáis allí.
- **Reformas de baños e integrales:** hay demanda. La página actual es genérica y tiene un PENDIENTE sobre qué oficios hacéis.
- **Tiendas de pintura:** hay demanda, pero la intención es navegacional (buscan una tienda concreta). Ver 7.
- **Inglés:** «ibiza painters».

---

## 3. URLs

Buenas en general: minúsculas, guiones, sin fechas ni parámetros, un solo criterio de barra final, y las mayúsculas redirigen a minúsculas.

- **Preposiciones en algunos slugs** (`/pintor-de-paredes-y-techos/`, `/pintores-de-fachadas/`): vienen de la web antigua o de la plantilla.
  - El dominio solo existe desde el 8-12-2024 y apenas tiene historial, así que hoy sería el único momento barato para cambiarlas.
  - **Aun así, no compensa:** se gana muy poco y obliga a meter 301.
- **`/pintura-barcos-carpinteria-exterior/` dice «barcos» y la página no habla de barcos** (PENDIENTE del propietario).
  - Si no pintáis barcos: cambiar a `/carpinteria-exterior-salitre/` con 301 **ahora**, antes de que Google la asiente.
- **Mezcla de nombres en castellano y catalán** en las URLs de municipio (`/san-antonio/` y `/santa-eulalia/` frente a `/sant-josep/` y `/sant-joan-de-labritja/`).
  - Lo correcto es usar el nombre que más se busca, y eso necesita volumen (pendiente).
  - No se toca sin datos: el title y el H1 ya llevan los dos nombres.

---

## 4. On-page

### 4.1 Title frente a H1

El máster dice que el title y el H1 no deben ser idénticos: el title es para el CTR en la SERP y el H1 para la página.

- **32 páginas tienen el title igual al H1**, por ejemplo:
  - `/pintores-para-comunidades/`, `/pintor-villas-alquiler-turistico/`, `/pintor-hoteles-apartamentos-turisticos/`, `/mantenimiento-pintura-temporada/` y `/tratamiento-humedades-moho/`;
  - `/pladur/` y `/escayolista/`;
  - 5 de escayola por localidad;
  - `/sant-francesc/`, `/sant-mateu/`, `/sant-vicent/` y `/cala-de-sant-vicent/`.
- **42 titles tienen menos de 45 caracteres.** El máster recomienda unos 50–60 (≈ 600 px). Ejemplos:
  - «Escayolista en Sant Jordi, Ibiza» (32);
  - «Pintor de brocha gorda en Ibiza» (31);
  - «Reformas y remodelaciones en Ibiza» (34).
- **Propuesta:** mantener el H1 y ampliar el title con un modificador de intención **verdadero**, sin inventar datos. Por ejemplo:
  - «Escayolista en Sant Jordi, Ibiza: techos y molduras»;
  - «Humedades y moho en Ibiza: tratamiento y pintura antimoho».
  - Nada de «X años» ni «garantía» mientras el propietario no lo confirme.
- **Marca al final del title:** el máster la pone en las páginas internas.
  - Hoy la «marca» es «Pintor Ibiza», que coincide con la keyword: añadirla no aporta.
  - Cuando haya **nombre comercial**, se valora ponerlo al final de los titles que tengan sitio y al principio en la portada.

### 4.2 Encabezados

- Sin saltos de jerarquía y sin puntos finales. Correcto.
- **En las 110 páginas indexables hay enlaces dentro de H3**: los títulos de las tarjetas de servicios y zonas.
  - El máster recomienda no meter enlaces en los encabezados.
  - Impacto bajo: se puede dejar el H3 como texto y poner el enlace en la tarjeta o en un «Ver …» debajo.
  - Prioridad baja.

### 4.3 Contenido

- Keyword en el H1 y en las primeras 100 palabras: sí.
- Longitud:
  - páginas de servicio, unas 300 palabras;
  - localidades, unas 340–470;
  - portada, 1.822.
- El máster ya no da una longitud objetivo. Lo que hay que comprobar es si cubren la intención mejor que lo que rankea, y en las de servicio con demanda real (pladur, microcemento, impermeabilización, humedades) se puede ganar con:
  - un **apartado de precio orientativo**, si está en `precios.json`;
  - **qué incluye el trabajo**;
  - **fotos propias**.
- **E-E-A-T:** sin autor, sin nombre de empresa y sin fotos de obras propias, la *experiencia* no se puede demostrar. Depende del propietario.

### 4.4 Precios

- Los precios se publican como `<ul>` de `<span>`, no como `<table>`.
- Para que Google y las IA puedan citar una cifra, conviene una **tabla de verdad**: `<table>` con `<caption>`, `<th scope="col">` y la fuente en la nota.
- Es un cambio solo en `tablaPrecios()` de `src/utils/bloques.js`.

---

## 5. Técnico

| Comprobación | Resultado | Nota |
|---|---|---|
| robots.txt | Correcto, con la línea Sitemap | Permite todo. Bien |
| Sitemap | 110 URLs, todas 200, indexables y autocanónicas | `lastmod` es el 2-12 en todas, porque todo se cambió ese día. Correcto |
| Canonical | Autocanónico en las 110 | — |
| `noindex` en `*.netlify.app` | Sí (`X-Robots-Tag`) | Bien: no duplica al dominio |
| http → https y www → sin www | Funciona | **`http://www.pintor-ibiza.com/...` hace 2 saltos** (a `https://www`, luego al dominio sin www). El máster pide un solo salto. Ver A2 |
| Barra final y mayúsculas | 301 a la versión correcta en un salto | Bien |
| 404 | Estado 404 real | Bien |
| `/tienda-pinturas/` | 200 + `noindex, follow` y fuera del sitemap | Coherente |
| JavaScript | Ninguno. HTML completo sin renderizar | Ideal para el rastreo |
| LCP de la portada | Imagen de cabecera con `fetchpriority="high"` y `srcset` | **También el logo lleva `fetchpriority="high"`** (500 × 500 px, se ve a 52 px de alto): compite con la LCP. Quitarlo es un cambio menor |
| **`priceRange` en `HousePainter`** | «8–15 €/m²» | Son **precios orientativos de mercado**, no los de la empresa. En el schema de la empresa afirman su rango de precios. **Quitarlo hasta que el propietario confirme sus precios** (regla de no inventar datos) |
| `FAQPage` | En 110 páginas | **Google retiró el rich result de FAQ el 7-5-2026** (y Search Console dejó de informar de él en junio). El marcado no perjudica y ayuda a entender la página, pero **no dará resultados enriquecidos**. La ventaja frente a la competencia es el texto de las respuestas, no el marcado |
| `BreadcrumbList` | En todas | El rich result ya no se muestra en móvil, solo en escritorio. Sigue siendo útil |

---

## 6. Enlazado interno

| Métrica (rastreo de `dist/`) | Resultado |
|---|---|
| Profundidad desde la portada (con menú) | Todas las páginas a ≤ 2 clics. **Excelente** (el máster pide ≤ 3) |
| Profundidad solo por enlaces de contenido | Todas a ≤ 2, salvo `/contacto/`, que solo se enlaza desde el menú y el pie |
| Páginas huérfanas | 0 |
| Enlaces a 3xx o 4xx | 0 |
| Enlaces por página (mediana / máximo) | 87 / 162. El megamenú suma unos 30 en cada página. Es aceptable para 110 páginas; no conviene añadir más bloques globales |

**Lo que añade el máster:**

1. **Anchors genéricos hacia páginas importantes.**
   - `/pintores-de-fachadas/` recibe 25 enlaces con el anchor «**fachadas**», a secas.
   - `/pintor-de-paredes-y-techos/` recibe 7 con «paredes y techos».
   - El máster pide anchors descriptivos con la keyword cuando sea natural: «pintores de fachadas en Ibiza», «pintor de paredes y techos». Se cambian en las tarjetas (`src/utils/enlaces.js` / `bloques.js`).
2. **Las migas usan «Portada», «Servicios» y «Zonas».**
   - Son los anchors que más se repiten de la web (en las 117 páginas) y no llevan keyword.
   - Propuesta: «Pintor Ibiza», «Servicios de pintura» y «Pintores por zonas», también en el `BreadcrumbList`.
3. **Teoría del primer enlace.** Hay 5 páginas que enlazan dos veces a la misma URL con anchors distintos:
   - **la portada:** cada tarjeta enlaza primero desde la imagen (Google toma el alt como anchor, p. ej. «Pintor para particulares removiendo la pintura sobre un plástico…») y después desde el título;
   - `/servicios-pintura/`, `/pladur/`, `/pintores-de-fachadas/` y `/cuanto-cobra-un-pintor/`.
   - Solución: un solo enlace por tarjeta, que envuelva la imagen y el título, o la imagen sin enlace.
4. **La portada recibe un solo enlace desde el contenido** (anchor «pintor en Ibiza»), más el logo y las migas.
   - Para la keyword principal conviene que las páginas que más se parecen enlacen a la portada con anchor exacto en el texto: `/pintor-de-brocha-gorda/`, `/pintores-particulares/`, `/empresa/` y `/servicios-pintura/`.
5. **Reparto:** `/presupuesto/` (112 enlaces de contenido) y `/precio/` (105) concentran el enlazado por los bloques globales.
   - Es coherente con el negocio, porque son las páginas de conversión.
   - Lo que falta es empuje a los **servicios con demanda**: `/microcemento/` e `/impermeabilizaciones/` reciben 11 cada uno, y `/pladur/` 19.

---

## 7. Contenidos y funnel

- La web es casi toda transaccional. El máster recomienda, en sectores así, contenido de **comparativas, precios orientativos, guías de elección y normativa**, con un **lead magnet de su etapa** y enlace a la página de servicio.
- No hay sección de guías. Ideas con base documental ya investigada (volumen pendiente):

| Contenido | Etapa | Fuente o base | Página de servicio a la que enlaza | Lead magnet (lo decide el propietario) |
|---|---|---|---|---|
| ¿Se puede pintar la fachada en verano en Ibiza? Horarios y zonas | Consideración | BOIB (Eivissa, confirmado; `normativa-obras-verano.md`) | `/pintores-de-fachadas/`, `/fachadas-ibiza-ciudad/` | Revisión de fachada antes de temporada |
| Cal o pintura plástica en una casa payesa | Consideración | Ya está en `/encalado-casas-payesas/` | `/encalado-casas-payesas/` | Visita y medición gratis |
| Cuándo pintar una villa de alquiler antes de la temporada | Conciencia | Calendario de temporada | `/mantenimiento-pintura-temporada/` | Plan de mantenimiento (si existe) |
| Humedad y salitre en casas junto al mar | Conciencia | Ya está en varias páginas | `/tratamiento-humedades-moho/` | Diagnóstico de humedades |

- **Publicar 1–2 meses antes del pico:** para el pico de enero a abril, en diciembre y enero.
- **Tiendas de pintura:** el autocompletado sugiere nombres de tiendas (Rubio, Fiona, Riera, Martínez, Palau).
  - Están **sin comprobar**: puede que no estén todas en Ibiza.
  - Si el propietario confirma cuáles recomienda, `/tienda-pinturas/` puede volver a indexarse.
  - Además, son una **fuente natural de enlaces locales** (proveedores).

---

## 8. Medición (máster: GSC, GA4, regex)

- **Search Console:** usar la **propiedad de dominio**, verificada por registro TXT en el DNS.
  - El DNS ya está en Netlify (NS1), así que el TXT se añade en el panel de DNS de Netlify.
  - Esa propiedad cubre http, https, www y sin www.
  - Después, enviar `https://pintor-ibiza.com/sitemap.xml`.
- **Bing Webmaster Tools:** importa además porque alimenta a ChatGPT Search y a Copilot. Se puede importar desde Search Console.
- **Regex para el informe de Rendimiento:**
  - Sin artistas ni empleo (Consulta → no coincide): `gisbert|kennedy|pomar|puget|monreal|zabala|amor|rosa|trabajo|empleo|oferta`
  - Locales (Página → coincide): `/(ibiza-ciudad|santa-eulalia|sant-josep|san-antonio|sant-joan-de-labritja|fachadas-|pladur-|escayolista-)`
  - Preguntas: `^(qué|que|cómo|como|cuánto|cuanto|cuál|cual|dónde|donde)\b`
- **Keywords que seguir desde el día 1:**
  - pintor ibiza, pintores ibiza, pintores en ibiza, empresa de pintores en ibiza;
  - pladur ibiza, escayolista ibiza, microcemento ibiza, impermeabilización ibiza, humedades ibiza;
  - mantenimiento villas ibiza, reformas baños ibiza;
  - pintor ibiza ciudad, pintor santa eulalia, pintor san antonio ibiza, pintor sant josep.
- **Conversiones:**
  - la web no pone cookies;
  - GA4 obliga a pedir consentimiento (`LEEME.md`);
  - para empezar basta con el recuento de envíos de web3forms y con Search Console.

---

## 9. SEO local y link building

El estado de partida y lo básico (Ficha de Google, NAP, reseñas, directorios) ya está en la auditoría del 2-12. El método del máster añade:

- **Perfil de Empresa:**
  - categoría principal «Pintor»;
  - secundarias solo si son reales: «Contratista de pladur», «Empresa de impermeabilización»…;
  - servicios cargados uno a uno con el nombre de cada página;
  - zona de servicio por municipios.
- **Programa de reseñas** sin incentivos (van contra las normas): pedirla al terminar cada obra y responder a todas.
  - El **texto** de la reseña con el servicio y la zona («pintaron la fachada en Santa Eulalia») ayuda.
- **Citaciones** con el mismo NAP: además de Páginas Amarillas, habitissimo, cronoshare y trustlocal, **Bing Places y Apple Business Connect**.
  - Cada una enlaza a la página correcta: la portada, o la del municipio si es una ficha local.
- **`LocalBusiness` completo** (`telephone`, dirección, `geo`, `openingHours`, `sameAs`) y un **mapa en `/contacto/`** cuando haya dirección.
- **Link building: proyecto «nuevo».** El máster dice que hay que replicar la normalidad del nicho, sin comprar enlaces.
  - Sin Ahrefs no se puede medir cuántos dominios enlazan a la competencia (pintoresenibiza.es, gruporeimar.com…).
  - **Cuando se autorice Ahrefs:** hacer un *link intersect* con los 4–5 competidores del estudio de la portada y sacar los dominios que enlazan a varios.
  - Mientras tanto, enlaces de negocio real:
    - proveedores (tiendas de pintura);
    - administradores de fincas (comunidades);
    - gestoras de villas de alquiler (mantenimiento);
    - asociaciones empresariales de Ibiza;
    - prensa local, si hay una obra que contar.
  - **Recuperación de enlaces:** el dominio antiguo vivió solo un año (de 2024 a 2025) y en francés, así que apenas tendrá enlaces. Las 301 de las URLs antiguas ya están hechas.

---

## 10. Plan priorizado

### A. Se puede hacer ya en el código (con tu visto bueno)

**Quick wins:**

| # | Qué | Dónde | Impacto |
|---|---|---|---|
| A1 | **Que no se indexen los `[PENDIENTE: …]`**: `noindex` en las 14 páginas mientras tengan marcador, o no pintar las frases con PENDIENTE (tampoco en el JSON-LD de FAQ de `/zonas/`). La web ya está en el dominio | `Base.astro` / `[...slug].astro` + `antes-de-publicar.py` | **Alto** |
| A2 | Una sola redirección para `http://www.`: regla `http://www.pintor-ibiza.com/* https://pintor-ibiza.com/:splat 301!` en `_redirects` | `public/_redirects` | Bajo |
| A3 | **Quitar `priceRange`** de `HousePainter` mientras sean precios de mercado y no los vuestros | `src/utils/negocio.js` / `Base.astro` | Medio (exactitud) |
| A4 | Desempatar las canibalizaciones de 2.3 en los titles: interiores sin «paredes y techos», cuánto cobra sin «m²», suelos sin «garajes», lacados y barnizado sin «puertas», con enlace a la página principal de cada pareja | Tandas + `tanda.py` | Medio |
| A5 | Title distinto del H1 en las 32 páginas iguales y titles de 50–60 caracteres en las 42 cortas, sin datos inventados | Tandas | Medio (CTR) |
| A6 | Anchors descriptivos: «pintores de fachadas en Ibiza», «pintor de paredes y techos»… en tarjetas y bloques. Migas «Pintor Ibiza / Servicios de pintura / Pintores por zonas» | `enlaces.js`, `bloques.js`, `Migas.astro` | Medio |
| A7 | Un solo enlace por tarjeta (imagen y título juntos) en la portada y en las 4 páginas con enlace doble | Tarjetas | Bajo-medio |
| A8 | Precios en `<table>` con `<caption>` y `<th>` | `tablaPrecios()` en `bloques.js` | Medio (AEO) |
| A9 | Quitar `fetchpriority="high"` del logo y servirlo a su tamaño (≈ 104 px) | `Header.astro` | Bajo |

**Estratégicos:**

| # | Qué | Impacto |
|---|---|---|
| A10 | Reforzar las 5 páginas de servicio con demanda (pladur, escayola, microcemento, impermeabilización, humedades): precio orientativo si existe, qué incluye, más enlaces internos desde servicios afines y desde la portada | Alto |
| A11 | Más enlaces de contenido hacia la portada con anchor «pintor en Ibiza» / «pintores en Ibiza» desde brocha gorda, particulares, empresa y servicios | Medio |
| A12 | Sección de guías (2–4 artículos de la tabla del punto 7), empezando por la normativa de obras en verano, que tiene fuente BOIB | Medio |
| A13 | Quitar los enlaces de los H3 de las tarjetas | Bajo |

### B. Necesita datos o decisiones del propietario

| # | Qué | Por qué |
|---|---|---|
| B1 | **Renovar el dominio antes del 8-12-2026** (RDAP no lo da por renovado) | Sin esto se pierde todo |
| B2 | **Decidir sobre los PENDIENTE**: contestar `PREGUNTAS-PROPIETARIO.md` o aceptar A1 | La web ya es indexable |
| B3 | **Search Console (propiedad de dominio, TXT en el DNS de Netlify) y Bing**: verificar y enviar el sitemap | Medir y acelerar la indexación |
| B4 | **Volúmenes**: acceso al Keyword Planner o autorizar Ahrefs (`/mcp`) | Validar la arquitectura, los nombres en castellano o catalán y la estacionalidad |
| B5 | **Nombre comercial, teléfono, dirección y horario** → NAP, `LocalBusiness` y marca en los titles | SEO local y E-E-A-T |
| B6 | **Perfil de Empresa de Google**, programa de reseñas y citaciones (con Bing Places y Apple Business Connect) | Es lo que mueve el mapa |
| B7 | ¿Pintáis **barcos**? Si no, cambiar la URL a `/carpinteria-exterior-salitre/` con 301 ya | Que la URL y el contenido coincidan |
| B8 | ¿Trabajáis en **Formentera**? Hay demanda | Página nueva |
| B9 | ¿Hacéis **reformas de baños o integrales**? Hay demanda | Reenfocar `/remodelaciones-reformas-proyectos/` |
| B10 | **¿Vuestros precios?** Si los confirmáis, vuelve `priceRange` y se pueden citar en titles y descripciones | CTR y exactitud |
| B11 | **Tiendas de pintura** que recomendáis (comprobadas) | Reindexar `/tienda-pinturas/` y enlaces locales |
| B12 | **Lead magnets** que de verdad ofrezcáis: visita y medición gratis, revisión de fachada antes de temporada, mantenimiento anual | Las guías del punto 7 |
| B13 | **Inglés:** ¿atendéis? Si es así, keyword research propio en inglés («ibiza painters», no «painter ibiza») | Hueco sin competencia |
| B14 | **Fotos reales de obras** y datos del equipo | E-E-A-T y conversión |
| B15 | **A las 12 semanas de indexar**: aplicar el criterio de 2.2 a las 60 páginas locales | Evitar *doorway pages* y concentrar la fuerza |
