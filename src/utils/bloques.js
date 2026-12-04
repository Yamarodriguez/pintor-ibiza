/* Bloques que los textos piden con un marcador HTML y que se pintan en la
   build desde los datos, para no copiar cifras ni listas en cada página:
     <!--precios:vivienda-->  tabla de precios.json (si está aprobada)
     <!--foto:F003-->         foto de src/data/fotos.json con su alt
     <!--bloque:servicios-->  tarjetas con las columnas del menú
     <!--bloque:zonas-->      municipios y localidades
   Si el dato aún no existe, el marcador se sustituye por algo neutro (o
   por nada) y la página sigue compilando. */
import precios from '../data/precios.json';
import fotos from '../data/fotos.json';
import zonas from '../data/zonas.json';
import { GRUPOS_SERVICIO } from './enlaces.js';
import { PRECIOS } from './negocio.js';
import { sinPendientes } from './pendientes.js';

const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

function tablaPrecios(grupo) {
  if (!PRECIOS) {
    return '<p class="tarifas__nota">Estamos revisando los precios orientativos de Ibiza. '
      + 'Mientras tanto, <a href="/presupuesto/">pide presupuesto</a> y te damos la cifra de tu trabajo.</p>';
  }
  /* Tabla de verdad (<table> con cabeceras), que es lo que buscadores y
     asistentes de IA leen y citan como dato; antes era una lista. */
  const filas = (precios[grupo] ?? [])
    .map((p) => `<tr><th scope="row">${esc(p.concepto)}</th><td>${esc(p.medio && p.medio !== '—' ? p.medio : p.rango)}</td></tr>`)
    .join('');
  return filas
    ? '<table class="tarifas"><thead><tr><th scope="col">Trabajo</th><th scope="col">Precio orientativo en Ibiza</th></tr></thead>'
      + `<tbody>${filas}</tbody></table><p class="tarifas__nota">${esc(precios.nota)}</p>`
    : '';
}

function foto(id, url) {
  const f = fotos[id];
  if (!f) return '';
  const alt = f.alts?.[url] ?? f.alt;
  const srcset = f.estrecha ? ` srcset="${f.estrecha} ${f.anchoEstrecha}w, ${f.src} ${f.ancho}w" sizes="(max-width: 760px) 100vw, 760px"` : '';
  const clase = f.ancho < 600 ? ' class="foto--pequena"' : '';
  return `<figure><img${clase} src="${f.src}"${srcset} width="${f.ancho}" height="${f.alto}" alt="${esc(alt)}" `
    + 'loading="lazy" decoding="async" /></figure>';
}

/* Solo la etiqueta <img>, para las tarjetas (el enlace y el figure los pone el texto). */
function fotoImg(id, url) {
  const f = fotos[id];
  if (!f) return '';
  const alt = f.alts?.[url] ?? f.alt;
  /* En las tarjetas la foto se ve a unos 280 px: si hay variante estrecha,
     el navegador la elige en vez de la grande. */
  const srcset = f.estrecha ? ` srcset="${f.estrecha} ${f.anchoEstrecha}w, ${f.src} ${f.ancho}w" sizes="(max-width: 700px) 50vw, 300px"` : '';
  return `<img src="${f.src}"${srcset} width="${f.ancho}" height="${f.alto}" alt="${esc(alt)}" loading="lazy" decoding="async" />`;
}

function servicios() {
  return GRUPOS_SERVICIO.map((g) => `<h3>${esc(g.titulo)}</h3><ul class="zonas">`
    + g.enlaces.map((e) => `<li><a href="${e.url}">${esc(e.texto)}</a></li>`).join('') + '</ul>').join('');
}

function listaZonas() {
  const Z = zonas.zonas;
  return zonas.grupos.map((g) => {
    const [mun, ...locs] = g.zonas;
    return `<h3><a href="/${mun}/">${esc(Z[mun].nombre)}</a></h3><ul class="zonas">`
      + locs.map((l) => `<li><a href="/${l}/">${esc(Z[l].nombre)}</a></li>`).join('') + '</ul>';
  }).join('');
}

export function aplicarBloques(html, url) {
  return sinPendientes(html)
    .replace(/<!--precios:(\w+)-->/g, (_, g) => tablaPrecios(g))
    .replace(/<!--foto:(F\d+)-->/g, (_, id) => foto(id, url))
    .replace(/<!--foto-img:(F\d+)-->/g, (_, id) => fotoImg(id, url))
    .replace(/<!--bloque:servicios-->/g, servicios)
    .replace(/<!--bloque:zonas-->/g, listaZonas);
}
