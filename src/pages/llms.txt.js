/* /llms.txt: índice en Markdown para asistentes de IA (formato de
   llmstxt.org). Se genera en cada build desde site.json, zonas.json y los
   JSON de páginas, así que un servicio o una zona nueva aparecen solos. */
import site from '../data/site.json';
import zonas from '../data/zonas.json';
import { puesta, SERVICIOS, PRECIOS } from '../utils/negocio.js';

const modulos = import.meta.glob('../content/pages/*.json', { eager: true });
const PAGINAS = Object.fromEntries(
  Object.values(modulos).map((m) => m.default ?? m).map((p) => [p.url, p])
);

const d = site.dominio;
/* El H1 describe la página mejor que el texto del menú. */
const enlace = (url, texto, nota) => {
  const h1 = PAGINAS[url]?.h1;
  const extra = nota ?? (h1 && h1 !== texto ? h1 : null);
  return `- [${texto}](${d}${url})${extra ? `: ${extra}` : ''}`;
};

const IDIOMAS = { es: 'castellano', ca: 'catalán', en: 'inglés', de: 'alemán', it: 'italiano', fr: 'francés' };

export function GET() {
  const Z = zonas.zonas;
  const zonasTexto = zonas.grupos.map((g) => {
    const [mun, ...locs] = g.zonas;
    const nombre = Z[mun].nombre === Z[mun].oficial ? Z[mun].nombre : `${Z[mun].nombre} (${Z[mun].oficial})`;
    const hijas = locs.map((l) => `[${Z[l].nombre}](${d}/${l}/)`).join(', ');
    return `- [${nombre}](${d}/${mun}/)${hijas ? `: ${hijas}` : ''}`;
  }).join('\n');

  const contacto = [
    `- [Pedir presupuesto gratis](${d}/presupuesto/): formulario web, respuesta sin compromiso`,
    `- [Contacto](${d}/contacto/)`,
    puesta(site.email) && `- Email: ${site.email}`,
    puesta(site.contacto?.telefono) && `- Teléfono: ${site.contacto.telefono}`,
  ].filter(Boolean);

  const precios = PRECIOS
    ? [...PRECIOS.vivienda, ...PRECIOS.pintor, ...PRECIOS.trabajos]
        .map((p) => `- ${p.concepto}: ${p.medio && p.medio !== '—' ? `${p.medio} de media (${p.rango})` : p.rango}`)
        .concat(`- ${PRECIOS.nota}`)
        .join('\n')
    : '';

  const texto = `# ${site.nombre}

> Pintores en la isla de Ibiza (Eivissa, Illes Balears). Pintura de pisos, casas payesas, villas, apartamentos turísticos, hoteles, locales y comunidades; fachadas, encalado, escayola y pladur. Presupuesto gratis y sin compromiso.

Trabajamos en los cinco municipios de Ibiza: Eivissa, Santa Eulària des Riu, Sant Josep de sa Talaia, Sant Antoni de Portmany y Sant Joan de Labritja.

## Datos clave

- Zona: isla de Ibiza
- Idiomas: ${(site.idiomas ?? ['es']).map((i) => IDIOMAS[i] ?? i).join(', ')}
- Presupuesto: gratis y sin compromiso, por formulario web
${precios}

Texto completo de las páginas principales: ${d}/llms-full.txt

## Empresa y contacto

${enlace('/', 'Inicio')}
${enlace('/empresa/', 'Empresa')}
${enlace('/precio/', 'Precios')}
${enlace('/cuanto-cobra-un-pintor/', '¿Cuánto cobra un pintor?')}
${contacto.join('\n')}

## Servicios de pintura

${enlace('/servicios-pintura/', 'Todos los servicios')}
${SERVICIOS.map((s) => enlace(s.url, s.texto)).join('\n')}

## Zonas de trabajo

${enlace('/zonas/', 'Todas las zonas')}
${zonasTexto}

Cada municipio tiene además página de fachadas, escayola y pladur, y las localidades más grandes, de escayola y pladur:
- ${d}/fachadas-{municipio}/
- ${d}/escayolista-{municipio}/
- ${d}/pladur-{municipio}/

## Optional

${site.pie.enlaces.map((e) => `- [${e.texto}](${d}${e.url})`).join('\n')}
- [Mapa del sitio](${d}/sitemap.xml)
`;

  return new Response(texto.replace(/\n{3,}/g, '\n\n'), {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
}
