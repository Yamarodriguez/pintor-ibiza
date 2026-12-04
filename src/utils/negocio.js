/* Datos del negocio que comparten el schema (Base.astro), las migas, el
   sitemap y llms.txt. Todo sale de site.json, zonas.json y precios.json
   (generados o aprobados), para no mantener listas aparte. */
import { execSync } from 'node:child_process';
import site from '../data/site.json';
import zonas from '../data/zonas.json';
import precios from '../data/precios.json';

/* Un valor solo se publica si ya está rellenado. */
export const puesta = (v) => Boolean(v) && !String(v).startsWith('PENDIENTE');

/* La isla y la comunidad autónoma, para areaServed. */
export const ISLA = {
  '@type': 'Place',
  name: 'Ibiza',
  alternateName: 'Eivissa',
  containedInPlace: { '@type': 'AdministrativeArea', name: 'Illes Balears' },
};

/* Todas las zonas: clave = slug de su página de pintores. */
export const ZONAS = zonas.zonas;

/* Servicio que ofrece cada familia de página local y su prefijo de URL. */
const FAMILIAS = [
  { prefijo: '', familia: 'pintores', servicio: 'Pintura de viviendas, villas, locales y comunidades' },
  { prefijo: 'fachadas-', familia: 'fachadas', servicio: 'Pintura y rehabilitación de fachadas' },
  { prefijo: 'escayolista-', familia: 'escayola', servicio: 'Escayola, molduras y falsos techos' },
  { prefijo: 'pladur-', familia: 'pladur', servicio: 'Tabiques y techos de pladur' },
];

/* Lugar de schema.org de una zona: localidad dentro de su municipio,
   municipio dentro de la isla. */
export function lugar(clave) {
  const z = ZONAS[clave];
  const municipio = ZONAS[z.municipio];
  const enMunicipio = { '@type': 'City', name: municipio.oficial, containedInPlace: ISLA };
  if (z.tipo === 'municipio') return enMunicipio;
  return { '@type': 'Place', name: z.oficial, containedInPlace: enMunicipio };
}

/* Si la URL es de una página local devuelve { clave, zona, servicio }. */
export function paginaLocal(url) {
  const slug = url.replace(/^\/|\/$/g, '');
  for (const f of FAMILIAS) {
    if (f.prefijo && !slug.startsWith(f.prefijo)) continue;
    const clave = slug.slice(f.prefijo.length);
    if (ZONAS[clave]?.familias.includes(f.familia)) {
      return { clave, zona: ZONAS[clave], servicio: f.servicio };
    }
  }
  return null;
}

/* Precios: solo se publican cuando el propietario aprueba la tabla
   (src/data/precios.json, "aprobado": true). Mientras tanto, null. */
export const PRECIOS = precios.aprobado ? precios : null;

/* Servicios del catálogo (todas las páginas de servicio). */
export const SERVICIOS = site.navegacion.find((e) => e.url === '/servicios-pintura/')?.hijos ?? [];

/* Padre de cada URL según site.navegacion, a cualquier profundidad:
   /jesus/ -> /santa-eulalia/ -> /zonas/. */
const PADRE = new Map();
(function recorrer(lista, padre) {
  for (const e of lista) {
    if (padre && e.url && e.url !== padre.url && !PADRE.has(e.url)) PADRE.set(e.url, padre);
    if (e.hijos) recorrer(e.hijos, e.url ? { url: e.url, texto: e.texto } : padre);
  }
})(site.navegacion, null);

/* Texto de cada eslabón de las migas (visibles y BreadcrumbList). El menú
   usa nombres cortos («Zonas», «Sant Josep»); en las migas se usa la
   palabra clave de la página a la que apuntan. */
const MIGAS = {
  '/': 'Pintor Ibiza',
  '/servicios-pintura/': 'Servicios de pintura',
  '/zonas/': 'Pintores por zonas',
  '/precio/': 'Precios de pintura',
  '/pintores-de-fachadas/': 'Pintores de fachadas',
  '/escayolista/': 'Escayolista',
  '/pladur/': 'Pladur',
};
export function textoMiga(url, texto) {
  if (MIGAS[url]) return MIGAS[url];
  const clave = url.replace(/^\/|\/$/g, '');
  if (ZONAS[clave]?.tipo === 'municipio') return `Pintores en ${ZONAS[clave].nombre}`;
  return texto;
}

/* Cadena de migas desde la portada hasta la página (sin incluirla). */
export function antepasados(url) {
  const cadena = [];
  let actual = PADRE.get(url);
  while (actual && actual.url !== '/' && cadena.length < 5) {
    cadena.unshift(actual);
    actual = PADRE.get(actual.url);
  }
  return cadena;
}

/* Fecha real del último commit que tocó cada JSON de src/content/pages/.
   Una sola llamada a git para todo el sitio. Si no hay git o el clon es
   superficial, devuelve un mapa vacío y el sitemap omite <lastmod>. */
let fechas;
export function fechaModificacion(archivo) {
  if (!fechas) {
    fechas = new Map();
    try {
      const opts = { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], maxBuffer: 64 * 1024 * 1024 };
      if (execSync('git rev-parse --is-shallow-repository', opts).trim() !== 'true') {
        const log = execSync('git log --format=@%cs --name-only -- src/content/pages', opts);
        let fecha = null;
        for (const linea of log.split('\n')) {
          if (linea.startsWith('@')) fecha = linea.slice(1);
          else if (linea && !fechas.has(linea.split('/').pop())) fechas.set(linea.split('/').pop(), fecha);
        }
      }
    } catch {
      /* sin git: se queda vacío */
    }
  }
  return fechas.get(archivo) ?? null;
}

/* Fecha del último commit de un archivo de datos compartido. */
const fechasDatos = new Map();
function fechaDato(ruta) {
  if (!fechasDatos.has(ruta)) {
    let fecha = null;
    try {
      fecha = execSync(`git log -1 --format=%cs -- ${ruta}`,
        { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim() || null;
    } catch { /* sin git */ }
    fechasDatos.set(ruta, fecha);
  }
  return fechasDatos.get(ruta);
}

/* Fecha de modificación real de una página: la de su JSON o, si es más
   reciente, la de los datos compartidos que pinta (tabla de precios o
   lista de zonas). Así <lastmod> y dateModified cambian cuando cambia lo
   que se ve, no solo cuando cambia su texto. */
export function fechaPagina(pagina, archivo) {
  const html = pagina.html ?? '';
  return [
    fechaModificacion(archivo),
    html.includes('<!--precios:') ? fechaDato('src/data/precios.json') : null,
    html.includes('<!--bloque:zonas-->') ? fechaDato('src/data/zonas.json') : null,
  ].filter(Boolean).sort().pop() ?? null;
}
