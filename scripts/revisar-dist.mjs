// Revisa la web ya compilada (dist/) sin navegador:
//  - todos los enlaces internos y las imágenes apuntan a algo que existe
//    (archivo en dist o regla de _redirects);
//  - cada página tiene un solo H1, title (≤ 60), meta description (≤ 160),
//    canonical correcto y JSON-LD que se puede leer;
//  - el sitemap solo lista páginas que existen y no tienen noindex;
//  - robots.txt, llms.txt y llms-full.txt existen.
// Uso: npm run build && node scripts/revisar-dist.mjs
import fs from 'node:fs';
import path from 'node:path';

const DIST = 'dist';
const DOMINIO = 'https://pintor-ibiza.com';
const errores = [];
const avisos = [];

const redirecciones = fs.readFileSync(path.join(DIST, '_redirects'), 'utf8')
  .split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#'))
  .map((l) => l.split(/\s+/)[0]);
const redirige = (u) => redirecciones.some((r) => r.endsWith('*') ? u.startsWith(r.slice(0, -1)) : r === u);

function existe(u) {
  const limpia = decodeURIComponent(u.split('#')[0].split('?')[0]);
  if (!limpia) return true;
  const f = path.join(DIST, limpia);
  if (fs.existsSync(f) && fs.statSync(f).isFile()) return true;
  if (fs.existsSync(path.join(f, 'index.html'))) return true;
  return redirige(limpia);
}

const paginas = [];
(function recorrer(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const r = path.join(d, e.name);
    if (e.isDirectory()) recorrer(r);
    else if (e.name.endsWith('.html')) paginas.push(r);
  }
})(DIST);

const urlDe = (f) => '/' + path.relative(DIST, f).replace(/\\/g, '/').replace(/index\.html$/, '').replace(/\.html$/, '');

for (const f of paginas) {
  const html = fs.readFileSync(f, 'utf8');
  const url = urlDe(f);
  const es404 = url === '/404';

  for (const m of html.matchAll(/(?:href|src)="(\/[^"]*)"/g)) {
    if (!existe(m[1])) errores.push(`${url}: enlace roto ${m[1]}`);
  }
  for (const m of html.matchAll(/srcset="([^"]+)"/g)) {
    for (const parte of m[1].split(',')) {
      const u = parte.trim().split(/\s+/)[0];
      if (u.startsWith('/') && !existe(u)) errores.push(`${url}: imagen de srcset rota ${u}`);
    }
  }
  const h1 = (html.match(/<h1[\s>]/g) || []).length;
  if (h1 !== 1) errores.push(`${url}: ${h1} H1`);
  const title = ((html.match(/<title>([^<]*)<\/title>/) || [])[1] ?? '').replace(/&#39;|&#x27;|&apos;/g, "'").replace(/&amp;/g, '&').replace(/&quot;/g, '"');
  if (!title) errores.push(`${url}: sin title`);
  else if (title.length > 60) avisos.push(`${url}: title de ${title.length} caracteres`);
  const desc = (html.match(/<meta name="description" content="([^"]*)"/) || [])[1] ?? '';
  if (!desc || desc === 'PENDIENTE') errores.push(`${url}: sin meta description`);
  else if (desc.length > 160) avisos.push(`${url}: description de ${desc.length} caracteres`);
  const canon = (html.match(/<link rel="canonical" href="([^"]*)"/) || [])[1];
  if (!es404 && canon !== DOMINIO + url) errores.push(`${url}: canonical ${canon}`);
  for (const m of html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
    try {
      const j = JSON.parse(m[1]);
      const tipos = (j['@graph'] || [j]).map((b) => b['@type']);
      if (!tipos.includes('HousePainter')) errores.push(`${url}: JSON-LD sin HousePainter`);
    } catch (e) {
      errores.push(`${url}: JSON-LD ilegible (${e.message})`);
    }
  }
  if (/PENDIENTE/.test(html.replace(/<!--[\s\S]*?-->/g, ''))) avisos.push(`${url}: texto PENDIENTE visible`);
}

const sitemap = fs.readFileSync(path.join(DIST, 'sitemap.xml'), 'utf8');
const enSitemap = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].replace(DOMINIO, ''));
for (const u of enSitemap) {
  const f = path.join(DIST, u, 'index.html');
  if (!fs.existsSync(f)) errores.push(`sitemap: ${u} no existe`);
  else if (/noindex/.test(fs.readFileSync(f, 'utf8').match(/<meta name="robots" content="([^"]*)"/)?.[1] ?? '')) {
    errores.push(`sitemap: ${u} tiene noindex`);
  }
}
for (const a of ['robots.txt', 'llms.txt', 'llms-full.txt', '404.html', '_redirects']) {
  if (!fs.existsSync(path.join(DIST, a))) errores.push(`falta ${a}`);
}

console.log(`${paginas.length} páginas HTML, ${enSitemap.length} URLs en el sitemap`);
const agrupar = (lista) => Object.entries(lista.reduce((acc, l) => {
  const k = l.replace(/^[^:]+: /, '');
  (acc[k] ||= []).push(l.split(':')[0]);
  return acc;
}, {})).map(([k, us]) => `${k} (${us.length}: ${us.slice(0, 4).join(', ')}${us.length > 4 ? '…' : ''})`);
if (avisos.length) console.log('AVISOS:\n  ' + agrupar(avisos).join('\n  '));
if (errores.length) {
  console.log('ERRORES:\n  ' + errores.join('\n  '));
  process.exit(1);
}
console.log('OK: sin enlaces rotos, un H1 por página, metadatos y JSON-LD correctos');
