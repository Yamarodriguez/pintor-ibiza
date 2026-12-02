# Paso 1 — Estructura de páginas, menú y zonas de pintor-ibiza.com

Propuesta del 1 de diciembre de 2026. **No hay textos escritos todavía**: esto es solo el esqueleto para aprobar.
Las URLs marcadas con ★ existían en la web antigua y se conservan tal cual (ver `paso-0-urls-antiguas.md`).

## 1. Páginas generales (10)

| URL | Página | Notas |
|---|---|---|
| `/` ★ | Portada: pintor en Ibiza | Servicios, precios orientativos, formulario, zonas, preguntas frecuentes |
| `/empresa/` ★ | Empresa | Solo datos reales que me des; lo demás `PENDIENTE` |
| `/presupuesto/` ★ | Presupuesto | Formulario web3forms |
| `/contacto/` ★ | Contacto | Formulario web3forms; teléfono solo si está en `site.json` |
| `/gracias/` | Gracias | `noindex`, destino del formulario |
| 404 | Página de error propia | |
| `/aviso-legal/` | Aviso legal | `noindex` hasta tener datos fiscales |
| `/politica-de-privacidad/` | Privacidad | `noindex` |
| `/politica-de-cookies/` | Cookies | `noindex` |
| `/condiciones/` | Condiciones del servicio | `noindex` (en Valencia la 4.ª era «Personalizar cookies», que sobra porque la web no pone cookies) |

## 2. Precios (3) + tienda (1)

| URL | Página |
|---|---|
| `/precio/` ★ | Precios de pintura en Ibiza (tabla con fuentes, pendiente de tu aprobación) |
| `/cuanto-cobra-un-pintor/` | Cuánto cobra un pintor en Ibiza (por hora, por día, por m²) |
| `/baratos/` ★ | Pintores baratos en Ibiza (recibe el 301 de `/economicos/`) |
| `/tienda-pinturas/` ★ | Tiendas de pintura en Ibiza: página informativa (existía; solo con tiendas que se puedan comprobar) |

## 3. Servicios: madre + 41 páginas

Madre: `/servicios-pintura/` ★. Las URLs son las mismas de Valencia para reutilizar código y enlaces internos.

**Viviendas (6)**

| URL | Servicio |
|---|---|
| `/pintor-piso/` ★ | Pintar pisos |
| `/casas/` ★ | Pintar casas y chalets |
| `/pintores-de-interiores/` ★ | Pintura de interiores |
| `/pintor-de-paredes-y-techos/` ★ | Paredes y techos |
| `/pintores-particulares/` | Pintores para particulares |
| `/pintar-bano/` | Pintar baños |

**Ibiza: turismo y casa payesa (5, nuevas)**

| URL | Servicio |
|---|---|
| `/encalado-casas-payesas/` | Encalado y pintura a la cal en casas payesas |
| `/pintor-villas-alquiler-turistico/` | Villas y casas de alquiler turístico |
| `/pintor-hoteles-apartamentos-turisticos/` | Hoteles y apartamentos turísticos |
| `/pintura-barcos-carpinteria-exterior/` | Barcos y carpintería exterior expuesta al salitre |
| `/mantenimiento-pintura-temporada/` | Mantenimiento entre temporadas (de noviembre a abril) |

**Edificios y empresas (6)**

| URL | Servicio |
|---|---|
| `/pintores-para-comunidades/` | Comunidades de propietarios |
| `/pintores-de-fachadas/` ★ | Fachadas (también índice de fachadas por zona) |
| `/pintura-de-exteriores/` | Pintura de exteriores (terrazas, muros, pérgolas) |
| `/pintores-para-empresas/` | Empresas, locales y oficinas |
| `/pintores-industriales/` ★ | Pintura industrial |
| `/suelos-epoxi-garajes/` | Suelos epoxi para garajes |

**Acabados y decoración (9)**

| URL | Servicio |
|---|---|
| `/quitar-gotele-alisar-paredes/` | Quitar gotelé y alisar paredes |
| `/pintura-decorativa-estucos/` | Estucos y pintura decorativa |
| `/empapelado-papel-pintado/` | Papel pintado |
| `/barnizado-de-madera/` | Barnizado de madera |
| `/lacados/` | Lacados |
| `/microcemento/` | Microcemento |
| `/pintura-ecologica-antibacteriana/` | Pintura ecológica y antibacteriana |
| `/pintor-mural/` ★ | Murales |
| `/diseno-3d/` | Diseño 3D |

**Reparación y especialidades (6)**

| URL | Servicio |
|---|---|
| `/tratamiento-humedades-moho/` | Humedades y moho |
| `/impermeabilizaciones/` | Impermeabilizaciones |
| `/pintar-reparar-grietas/` | Grietas |
| `/pladur/` | Pladur (también índice de pladur por zona) |
| `/escayolista/` | Escayola (también índice de escayola por zona) |
| `/pintor-piscinas/` ★ | Piscinas |

**Carpintería, metal y pequeños trabajos (7)**

| URL | Servicio |
|---|---|
| `/pintor-muebles/` ★ | Muebles |
| `/pintar-puerta/` | Puertas |
| `/pintar-porton/` | Portones |
| `/pintar-rejas/` | Rejas |
| `/pintar-barandilla/` | Barandillas |
| `/pintar-suelo/` | Suelos |
| `/pintar-molduras-zocalos/` | Molduras y zócalos |

**Otros (2)**

| URL | Servicio |
|---|---|
| `/remodelaciones-reformas-proyectos/` | Reformas |
| `/pintor-de-brocha-gorda/` ★ | Pintor de brocha gorda (URL antigua) |

**Páginas de Valencia que propongo NO crear** porque se pisan con otras de la lista (en Valencia compiten entre sí): `/gotele/` y `/alisado-de-paredes/` (van dentro de `/quitar-gotele-alisar-paredes/`), `/pintar-paredes/` y `/pintar-techo/` (dentro de `/pintor-de-paredes-y-techos/`), `/preparar-superficies-pintar/` y `/reformas-pladur/` (dentro de `/pladur/` y de reformas). Las fotos indexadas `alisado-de-paredes.jpg` y `Gotele.jpg` siguen existiendo en su ruta.

## 4. Zonas: hub + 5 municipios + 23 localidades

Hub: `/zonas/`, agrupado por municipio. Población y fuentes en `fuentes-zonas.md` (INE e IBESTAT 2025).
El H1 y el título llevan el nombre que se busca; el otro nombre va en el cuerpo.

**Municipios (5)**

| URL | H1 (propuesto) | Habitantes (INE 2025) |
|---|---|---|
| `/ibiza-ciudad/` | Pintor en Ibiza ciudad (Eivissa) | 55.337 |
| `/santa-eulalia/` | Pintor en Santa Eulalia (Santa Eulària des Riu) | 42.479 |
| `/sant-josep/` | Pintor en Sant Josep de sa Talaia (San José) | 29.761 |
| `/san-antonio/` | Pintor en San Antonio (Sant Antoni de Portmany) | 29.132 |
| `/sant-joan-de-labritja/` | Pintor en Sant Joan de Labritja (San Juan) | 7.046 |

La portada sigue siendo «pintor Ibiza» para toda la isla. `/ibiza-ciudad/` se centra en la ciudad para no competir con ella.

**Localidades (23)**

| Municipio | URL | Localidad | Habitantes (IBESTAT 2025) | Qué la hace distinta |
|---|---|---|---|---|
| Eivissa | `/dalt-vila/` | Dalt Vila | — | Recinto amurallado y patrimonio de la UNESCO, cuestas sin coche y casas antiguas de muro grueso |
| Eivissa | `/la-marina-sa-penya/` | La Marina y Sa Penya | — | Edificios antiguos junto al puerto, calles estrechas y carga y descarga limitada |
| Eivissa | `/figueretes/` | Ses Figueretes | — | Bloques de apartamentos de los años 60 y 70 en primera línea y muchas comunidades |
| Eivissa | `/es-viver/` | Es Viver | — | Edificios residenciales y apartamentos turísticos junto a la playa |
| Eivissa | `/talamanca/` | Talamanca | — | Villas y apartamentos frente a la bahía, con salitre |
| Sant Josep | `/playa-den-bossa/` | Platja d'en Bossa | 2.738 | Hoteles y apartamentos turísticos; repartida entre Sant Josep y Eivissa |
| Sant Josep | `/cala-de-bou/` | Cala de Bou (con Sant Agustí) | 9.836 | Urbanizaciones de la bahía de Portmany y muchas comunidades |
| Sant Josep | `/sant-jordi/` | Sant Jordi de ses Salines (con Sa Carroca) | 3.710 + 2.336 | Pueblo con iglesia fortificada, adosados y viviendas de residentes cerca del aeropuerto |
| Sant Josep | `/cala-vedella/` | Cala Vedella | 1.244 | Villas en ladera con mucha exposición al mar |
| Sant Josep | `/cala-tarida/` | Cala Tarida | 1.232 | Villas y casas de alquiler turístico en la costa oeste |
| Sant Josep | `/es-cubells/` | Es Cubells | 899 | Villas de gama alta sobre acantilado, casas sueltas y accesos difíciles |
| Sant Antoni | `/sant-rafel/` | Sant Rafel de sa Creu | 2.819 | Pueblo de interior, casas payesas y naves |
| Sant Antoni | `/santa-agnes/` | Santa Agnès de Corona (Santa Inés) | 422 | Casas payesas aisladas con camino de tierra (**opcional**: hay poca gente) |
| Santa Eulària | `/jesus/` | Jesús | 3.717 | Barrio residencial pegado a Ibiza ciudad, con pisos y casas |
| Santa Eulària | `/puig-den-valls/` | Puig d'en Valls | 3.704 | Pisos y adosados de residentes, junto a la ciudad |
| Santa Eulària | `/sant-carles/` | Sant Carles de Peralta | 5.927 (entidad) | Pueblo, casas payesas y villas del noreste |
| Santa Eulària | `/santa-gertrudis/` | Santa Gertrudis | 2.975 (entidad) | Pueblo de interior, casas payesas restauradas y villas |
| Santa Eulària | `/es-canar/` | Es Canar | 1.690 | Hoteles y apartamentos de costa |
| Santa Eulària | `/cala-llonga/` | Cala Llonga | 1.504 | Urbanización en ladera y apartamentos turísticos |
| Santa Eulària | `/roca-llisa/` | Roca Llisa | 807 | Urbanización de villas con campo de golf |
| Sant Joan | `/sant-miquel/` | Sant Miquel de Balansat | 2.260 (entidad) | Pueblo y Port de Sant Miquel, casas payesas del norte |
| Sant Joan | `/sant-llorenc/` | Sant Llorenç de Balàfia | 1.901 | Casas payesas y torres de defensa, interior rural |
| Sant Joan | `/portinatx/` | Portinatx | 756 | Hoteles y villas en la punta norte, lejos de los almacenes |

Las descripciones de la última columna son el enfoque previsto. Cada dato concreto (UNESCO, golf, torres) se comprobará en una fuente antes de publicarlo.

**Que no tienen página propia**, aunque se nombran en su municipio:
- Sant Agustí (55 habitantes en el pueblo) va en Cala de Bou, y Sa Carroca va en Sant Jordi.
- Sant Mateu, Buscastell, Sant Francesc de s'Estany, Sant Vicent de sa Cala, Cala de Sant Vicent, Ca n'Escandell, Cas Serres y Puig des Molins tienen poca población o no son un barrio residencial.
- Propongo juntar **La Marina y Sa Penya** en una sola página porque son contiguas y muy parecidas. Por separado saldrían casi iguales, que es justo lo que nos hundió en Valencia.

**Formentera: pendiente de que me digas si trabajas allí.** Es un municipio aparte (11.661 habitantes según el INE). Si trabajas allí, haría una sola página, `/formentera/`, con la logística del barco y sin páginas por pueblo.

### Fachadas, pladur y escayola por zona

No tengo datos de volumen de búsqueda por localidad. El conector de Ahrefs está instalado pero sin autorizar (se autoriza con `/mcp`), y tampoco tengo un export de Search Console. Por eso propongo empezar **solo con los 5 municipios**:

- 5 de fachadas: `/fachadas-ibiza-ciudad/`, `/fachadas-santa-eulalia/`, `/fachadas-sant-josep/`, `/fachadas-san-antonio/`, `/fachadas-sant-joan-de-labritja/`
- 5 de pladur: `/pladur-…/` con los mismos 5
- 5 de escayola: `/escayolista-…/` con los mismos 5

Son **15 páginas**, enlazadas desde `/pintores-de-fachadas/`, `/pladur/` y `/escayolista/`. Si más adelante los datos lo justifican, se añaden las de Cala de Bou, Jesús o Platja d'en Bossa.

## 5. Menú

**Menú principal (megamenú):**

- **Servicios**, en 5 columnas: Viviendas · Ibiza: turismo y casa payesa · Edificios y empresas · Acabados · Reparación. Abajo, «Ver todos los servicios».
  - Carpintería, metal y pequeños trabajos no van en el menú. Salen en `/servicios-pintura/` y en los bloques de «otros servicios», igual que en Valencia.
- **Precios:** Precios de pintura · Cuánto cobra un pintor · Pintores baratos.
- **Zonas:** Ibiza ciudad · Santa Eulalia · Sant Josep · San Antonio · Sant Joan, más «Ver todas las zonas».
- **Empresa** · **Contacto** · botón **Presupuesto gratis**.

**Pie de página, en 4 columnas:**
- Pintor Ibiza: portada, empresa, presupuesto, contacto, tienda.
- Servicios: pisos, fachadas, villas, encalado, todos.
- Precios.
- Zonas: los 5 municipios y todas.

## 6. Recuento

| Bloque | Páginas |
|---|---|
| Generales (incluidas gracias, 404 y legales) | 10 |
| Precios y tienda | 4 |
| Servicios (madre + 41) | 42 |
| Zonas (hub + 5 + 23) | 29 |
| Fachadas, pladur y escayola por municipio | 15 |
| **Total** | **100** (94 indexables: sin gracias, 404 y las 4 legales) |

Las 23 localidades, los 5 municipios y las 15 de servicio-zona (43 páginas) llevan texto propio y pasan el control de parecido (ningún par por encima del 4 %).

## 7. Versión en inglés (propuesta, opcional)

Tiene sentido si atiendes en inglés: muchos dueños de villas son extranjeros. Propuesta:
- `/en/` con la portada, villas, fachadas y exterior, interiores, mantenimiento entre temporadas, hoteles y contacto/presupuesto, con `hreflang` entre cada pareja.
- Sin páginas de zona en inglés.
- Se haría al final, después de la versión en castellano.

## 8. Lo que necesito de ti para seguir

1. ¿Apruebas esta estructura? En concreto: no crear las 6 páginas solapadas de Valencia, juntar La Marina y Sa Penya, y hacer servicio-zona solo en los 5 municipios.
2. ¿Formentera sí o no?
3. ¿Haces de verdad **pintura de barcos**? Si no, esa página se queda en «carpintería exterior y salitre», sin barcos.
4. ¿Atiendes en inglés? Con eso decidimos el punto 7.

## Ampliación del 2-12-2026

A petición del propietario se añaden 5 localidades más: Sant Francesc de s'Estany (Sant Josep), Sant Mateu d'Albarca y Buscastell (Sant Antoni), Sant Vicent de sa Cala y Cala de Sant Vicent (Sant Joan). Fuentes en `fuentes-zonas-detalle-3.md`. Total: **105 páginas** (99 indexables).
