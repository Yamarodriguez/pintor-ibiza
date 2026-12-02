# Lo que falta y solo puedes decidir tú (actualizado el 1-12-2026)

Mientras quede algo de esto, la web no está lista para publicar. Los textos tienen marcadores `[PENDIENTE: …]` que se sustituyen con tus respuestas.

## 1. Urgente
- **El dominio caduca el 8-12-2026.** Renuévalo en OVH.

## 2. Datos del negocio (para `site.json`, empresa, contacto, schema y legales)
- Nombre comercial.
- Teléfono y WhatsApp.
- Email de contacto.
- Dirección o municipio base.
- Horario de atención.
- Plazo de respuesta habitual a los mensajes.
- Desde cuándo trabajáis en Ibiza y cuántas personas forman el equipo.
- Idiomas en que atendéis.
- Ficha de Google Business (enlace) o «no tengo».
- Razón social, NIF y dirección fiscal, para las 4 páginas legales, que siguen sin texto y en `noindex`.
- Seguro de responsabilidad civil: si lo tenéis.
- Claves:
  - web3forms (accessKey): **hecho el 2-12-2026**, los mensajes llegan a Hotmail;
  - Google Analytics (G-…);
  - verificación de Search Console y de Bing.

## 3. Precios
- **Resuelto el 2-12-2026:** se publican como precios orientativos de mercado, con sus fuentes. Si quieres poner tus propios precios, se cambian en `src/data/precios.json` y en las tres frases que los citan (portada, `/precio/` y `/cuanto-cobra-un-pintor/`).

## 4. Servicios que no he dado por hechos
| Página | Pregunta |
|---|---|
| /pintura-barcos-carpinteria-exterior/ | ¿Pintáis barcos? Ahora el texto solo habla de carpintería exterior y salitre |
| /zonas/ | ¿Trabajáis en Formentera? |
| /diseno-3d/ | ¿Ofrecéis diseño 3D? ¿Tiene coste? ¿Cómo se entrega? |
| /lacados/ | ¿Laca en taller propio o externo? |
| /pintor-mural/ | ¿Los murales artísticos los hacéis vosotros o con un colaborador? |
| /remodelaciones-reformas-proyectos/ | ¿Reformas completas de baños y cocinas o solo acabados? ¿Qué oficios hacéis o subcontratáis? |
| /pintores-industriales/ | ¿Plataforma elevadora propia o alquilada? |
| /pintores-para-comunidades/ | ¿Asistís a juntas de propietarios? |
| /pladur-san-antonio/ | ¿Aislamientos acústicos certificados o solo montaje? |
| /mantenimiento-pintura-temporada/ | ¿Ofrecéis mantenimiento anual pactado? |
| /pintores-para-empresas/ | Datos de facturación para empresas |
| /empresa/ y /pintor-villas-alquiler-turistico/ | ¿Coordináis obras con propietarios que no viven en la isla? ¿En qué idiomas? |
| /tienda-pinturas/ | ¿Qué tiendas de pintura de Ibiza recomiendas? Solo se publicarán tiendas comprobadas |

## 5. Fotos
- Las fotos de Valencia dan para poco: de 413 solo 18 son distintas y limpias (ver `analisis/fotos/resumen-fotos.md`).
- Para las cabeceras hace falta **una de estas tres cosas**:
  - permitir pexels.com o unsplash.com en el navegador integrado;
  - una clave gratuita de Pexels;
  - fotos reales de vuestros trabajos, que son la mejor opción.

## 6. Versión en inglés
- ¿Atendéis en inglés? Si es así, propongo `/en/` solo para la portada, villas, fachadas, interiores, mantenimiento, hoteles y contacto, con `hreflang`.
