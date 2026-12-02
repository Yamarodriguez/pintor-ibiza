/* Interlinking de toda la web. Se calcula desde zonas.json y menu.json:
   añadir una zona o un servicio solo exige volver a ejecutar
   scripts/estructura.py, nunca tocar las páginas. */
import zonas from '../data/zonas.json';
import menu from '../data/menu.json';

const ZONAS = zonas.zonas;

/* Cuántas zonas cercanas enlaza cada página. */
const CERCANAS = 6;

/* Cada familia: cómo se llama la página de una zona y cuál es su índice.
   Los municipios tienen las 4; las localidades solo la de pintores. */
export const FAMILIAS = {
  pintores: {
    url: (base) => `/${base}/`,
    texto: (nombre) => `Pintores en ${nombre}`,
    plural: 'Pintores',
    padre: { url: '/zonas/', todas: 'Ver todas las zonas' },
  },
  fachadas: {
    url: (base) => `/fachadas-${base}/`,
    texto: (nombre) => `Fachadas en ${nombre}`,
    plural: 'Fachadas',
    padre: { url: '/pintores-de-fachadas/', todas: 'Ver fachadas en todos los municipios' },
  },
  escayola: {
    url: (base) => `/escayolista-${base}/`,
    texto: (nombre) => `Escayolista en ${nombre}`,
    plural: 'Escayolistas',
    padre: { url: '/escayolista/', todas: 'Ver escayolistas en todos los municipios' },
  },
  pladur: {
    url: (base) => `/pladur-${base}/`,
    texto: (nombre) => `Pladur en ${nombre}`,
    plural: 'Pladur',
    padre: { url: '/pladur/', todas: 'Ver pladur en todos los municipios' },
  },
};

const MUNICIPIOS = zonas.grupos.map((g) => g.zonas[0]);

/* Zonas que tienen página de una familia: primero los municipios, luego las
   localidades que la tengan (pladur y escayola solo en las grandes). */
const conFamilia = (familia) => [
  ...MUNICIPIOS.filter((b) => ZONAS[b].familias.includes(familia)),
  ...Object.keys(ZONAS).filter((b) => ZONAS[b].tipo === 'localidad' && ZONAS[b].familias.includes(familia)),
];

/* Índice inverso: de cada URL local a su zona y familia. */
const POR_URL = new Map();
for (const [base, z] of Object.entries(ZONAS)) {
  for (const familia of z.familias) {
    if (!FAMILIAS[familia]) throw new Error(`zonas.json: familia desconocida «${familia}»`);
    POR_URL.set(FAMILIAS[familia].url(base), { base, familia });
  }
}

/* Convierte un nombre de grupo en el ancla de /zonas/#...: sin tildes,
   apóstrofos ni espacios. */
export const anclaGrupo = (nombre) =>
  nombre
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .toLowerCase()
    .replace(/['’]/g, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');

/* Las zonas como enlaces de una familia: lo usan /zonas/ y los índices.
   Pintores: un grupo por municipio. Resto: un solo grupo con los municipios. */
export function gruposDeFamilia(familia) {
  const f = FAMILIAS[familia];
  if (familia === 'pintores') {
    return zonas.grupos.map((g) => ({
      nombre: g.nombre,
      ancla: anclaGrupo(g.nombre),
      enlaces: g.zonas.map((base) => ({ url: f.url(base), texto: ZONAS[base].nombre })),
    }));
  }
  return [{
    nombre: 'la isla de Ibiza',
    ancla: 'municipios',
    enlaces: conFamilia(familia).map((base) => ({ url: f.url(base), texto: ZONAS[base].nombre })),
  }];
}

/* Siguientes elementos de una lista, de forma circular, para que todas las
   páginas reciban el mismo número de enlaces. */
const siguientes = (lista, actual, n) => {
  const i = lista.indexOf(actual);
  const total = Math.min(n, lista.length - 1);
  return Array.from({ length: total }, (_, k) => lista[(i + k + 1) % lista.length]);
};

/* Enlaces del pie de una página de zona. */
export function enlacesDeZona(url) {
  const local = POR_URL.get(url);
  if (!local) return null;
  const { base, familia } = local;
  const z = ZONAS[base];
  const f = FAMILIAS[familia];
  const municipio = ZONAS[z.municipio];
  const grupo = zonas.grupos.find((g) => g.zonas[0] === z.municipio).zonas;

  if (z.tipo === 'localidad') {
    /* Localidad: sus otros servicios (si es de las grandes), los de su
       municipio y las zonas vecinas que tengan la misma familia. */
    const propios = z.familias.filter((k) => k !== familia)
      .map((k) => ({ url: FAMILIAS[k].url(base), texto: FAMILIAS[k].texto(z.nombre) }));
    const delMunicipio = municipio.familias
      .map((k) => ({ url: FAMILIAS[k].url(z.municipio), texto: FAMILIAS[k].texto(municipio.nombre) }));
    const vecinas = familia === 'pintores' ? grupo : conFamilia(familia);
    return {
      tituloServicios: propios.length ? `Más servicios en ${z.nombre} y ${municipio.nombre}` : `Más servicios en ${municipio.nombre}`,
      servicios: [...propios, ...delMunicipio],
      tituloCercanas: familia === 'pintores' ? `Pintores cerca de ${z.nombre}` : `${f.plural} en otras zonas de Ibiza`,
      cercanas: siguientes(vecinas, base, CERCANAS).map((o) => ({ url: f.url(o), texto: f.texto(ZONAS[o].nombre) })),
      indice: f.padre,
    };
  }

  /* Municipio: sus otras familias; en la de pintores, sus localidades;
     en las demás, la misma familia en los otros municipios. */
  const servicios = z.familias
    .filter((k) => k !== familia)
    .map((k) => ({ url: FAMILIAS[k].url(base), texto: FAMILIAS[k].texto(z.nombre) }));
  const cercanas = familia === 'pintores' && grupo.length > 1
    ? grupo.slice(1).map((o) => ({ url: f.url(o), texto: f.texto(ZONAS[o].nombre) }))
    : siguientes(conFamilia(familia), base, CERCANAS).map((o) => ({ url: f.url(o), texto: f.texto(ZONAS[o].nombre) }));
  return {
    tituloServicios: `Más servicios en ${z.nombre}`,
    servicios,
    tituloCercanas: familia === 'pintores' && grupo.length > 1
      ? `Pintores en las localidades de ${z.nombre}`
      : `${f.plural} en otras zonas de Ibiza`,
    cercanas,
    indice: f.padre,
  };
}

/* Todos los servicios por grupos: las columnas del menú más los que no caben
   en él. /servicios-pintura/ los lista todos, así ninguno queda sin enlaces. */
export const GRUPOS_SERVICIO = [
  ...menu.principal.find((e) => e.columnas).columnas,
  ...menu.serviciosFueraDelMenu,
];

/* Enlaces de una página de servicio: los demás de su grupo. */
export function enlacesDeServicio(url) {
  const grupo = GRUPOS_SERVICIO.find((c) => c.enlaces.some((e) => e.url === url));
  if (!grupo) return null;
  return {
    titulo: grupo.titulo,
    relacionados: grupo.enlaces.filter((e) => e.url !== url),
  };
}
