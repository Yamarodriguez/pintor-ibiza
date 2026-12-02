"""Auditoría SEO + AEO de la web compilada (dist/). Solo lee, no cambia nada.

Uso: npm run build && python scripts/auditoria.py
Escribe analisis/auditoria-datos.json con las cifras por página y saca un
resumen por pantalla.
"""
import collections
import json
import pathlib
import re
import statistics

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DIST = RAIZ / 'dist'
DOM = 'https://pintor-ibiza.com'


def texto(h):
    h = re.sub(r'<(script|style)[\s\S]*?</\1>', ' ', h)
    h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', h).strip()


paginas = {}
for f in DIST.rglob('*.html'):
    rel = '/' + f.relative_to(DIST).as_posix()
    url = rel.replace('index.html', '') if rel.endswith('index.html') else rel.replace('.html', '/')
    paginas[url] = f.read_text(encoding='utf-8')

datos, entrantes = {}, collections.Counter()
for url, h in paginas.items():
    main = re.search(r'<main[\s\S]*?</main>', h)
    main = main.group(0) if main else h
    robots = (re.search(r'<meta name="robots" content="([^"]+)"', h) or [None, ''])[1]
    title = (re.search(r'<title>([^<]*)</title>', h) or [None, ''])[1].replace('&#39;', "'")
    desc = (re.search(r'<meta name="description" content="([^"]*)"', h) or [None, ''])[1]
    h1 = re.findall(r'<h1[^>]*>([\s\S]*?)</h1>', h)
    h2 = [texto(x) for x in re.findall(r'<h2[^>]*>([\s\S]*?)</h2>', main)]
    h3 = [texto(x) for x in re.findall(r'<h3[^>]*>([\s\S]*?)</h3>', main)]
    imgs = re.findall(r'<img [^>]*>', main)
    ld = re.search(r'<script type="application/ld\+json">([\s\S]*?)</script>', h)
    tipos = [b['@type'] for b in json.loads(ld.group(1))['@graph']] if ld else []
    faq = len(re.findall(r'class="pregunta"', main))
    # Enlaces internos del contenido (sin cabecera ni pie).
    enlaces = set(re.findall(r'href="(/[^"#?]*)"', main))
    for e in enlaces:
        if e != url:
            entrantes[e] += 1
    # AEO: ¿el primer párrafo tras cada H2 responde en ≤ 60 palabras?
    tras_h2 = re.findall(r'</h2>\s*(?:<[^p][^>]*>\s*)*<p>([\s\S]*?)</p>', main)
    cortos = sum(1 for p in tras_h2 if len(texto(p).split()) <= 60)
    hero = re.search(r'class="intro__fondo"[^>]*src="([^"]+)"', h) or re.search(r'<img[^>]*class="intro__fondo"[^>]*>', h)
    hero_src = re.search(r'src="([^"]+)"', hero.group(0)).group(1) if hero else None
    peso_img = sum((DIST / s.lstrip('/')).stat().st_size for s in re.findall(r'src="(/[^"]+\.(?:webp|jpg|png))"', h)
                   if (DIST / s.lstrip('/')).exists())
    datos[url] = {
        'indexable': 'noindex' not in robots,
        'title': title, 'title_len': len(title), 'desc_len': len(desc),
        'h1': len(h1), 'h2': len(h2), 'h3': len(h3),
        'palabras': len(texto(main).split()),
        'imagenes': len(imgs), 'sin_alt': sum(1 for i in imgs if 'alt=""' in i or ' alt=' not in i),
        'sin_medidas': sum(1 for i in imgs if 'width=' not in i),
        'schema': tipos, 'faq': faq, 'enlaces_salida': len(enlaces),
        'h2_con_respuesta_corta': cortos, 'h2_total_parrafo': len(tras_h2),
        'tabla_o_lista': bool(re.search(r'<(table|ul class="tarifas"|ol)', main)),
        'pendiente_visible': len(re.findall(r'PENDIENTE', texto(main))),
        'html_kb': round(len(h.encode()) / 1024, 1),
        'img_kb': round(peso_img / 1024, 1),
        'hero': hero_src,
    }
for url in datos:
    datos[url]['enlaces_entrada'] = entrantes.get(url, 0)

ind = {u: d for u, d in datos.items() if d['indexable']}
css = sum(p.stat().st_size for p in (DIST / '_astro').glob('*.css'))
fuentes = sum(p.stat().st_size for p in (DIST / '_astro').glob('*.woff2'))
resumen = {
    'paginas': len(datos), 'indexables': len(ind),
    'title_fuera_30_60': [u for u, d in ind.items() if not 30 <= d['title_len'] <= 60],
    'desc_fuera_110_160': [u for u, d in ind.items() if not 110 <= d['desc_len'] <= 160],
    'titles_repetidos': [t for t, n in collections.Counter(d['title'] for d in ind.values()).items() if n > 1],
    'sin_ibiza_en_title': [u for u, d in ind.items() if 'ibiza' not in d['title'].lower() and 'eivissa' not in d['title'].lower()],
    'h1_distinto_de_1': [u for u, d in datos.items() if d['h1'] != 1],
    'palabras_mediana': statistics.median(d['palabras'] for d in ind.values()),
    'palabras_min': min((d['palabras'], u) for u, d in ind.items()),
    'h2_mediana': statistics.median(d['h2'] for d in ind.values()),
    'sin_faq': [u for u, d in ind.items() if d['faq'] == 0],
    'faq_total': sum(d['faq'] for d in ind.values()),
    'sin_service_schema': [u for u, d in ind.items() if 'Service' not in d['schema']],
    'imagenes_sin_alt': sum(d['sin_alt'] for d in ind.values()),
    'imagenes_sin_medidas': sum(d['sin_medidas'] for d in ind.values()),
    'paginas_con_pendiente_visible': [u for u, d in ind.items() if d['pendiente_visible']],
    'entrada_minima': sorted((d['enlaces_entrada'], u) for u, d in ind.items())[:8],
    'entrada_mediana': statistics.median(d['enlaces_entrada'] for d in ind.values()),
    'respuesta_corta_pct': round(100 * sum(d['h2_con_respuesta_corta'] for d in ind.values())
                                 / max(1, sum(d['h2_total_parrafo'] for d in ind.values()))),
    'con_tabla_o_lista': sum(1 for d in ind.values() if d['tabla_o_lista']),
    'html_kb_mediana': statistics.median(d['html_kb'] for d in ind.values()),
    'img_kb_portada': datos['/']['img_kb'],
    'img_kb_max': max((d['img_kb'], u) for u, d in ind.items()),
    'css_kb': round(css / 1024, 1), 'fuentes_kb': round(fuentes / 1024, 1),
    'heroes_repetidos': collections.Counter(d['hero'] for d in ind.values()).most_common(3),
    'llms_kb': round((DIST / 'llms.txt').stat().st_size / 1024, 1),
    'llms_full_kb': round((DIST / 'llms-full.txt').stat().st_size / 1024, 1),
    'robots_bots_ia': re.findall(r'User-agent: (\S+)', (DIST / 'robots.txt').read_text(encoding='utf-8')),
}
(RAIZ / 'analisis' / 'auditoria-datos.json').write_text(
    json.dumps({'resumen': resumen, 'paginas': datos}, ensure_ascii=False, indent=1), encoding='utf-8')
for k, v in resumen.items():
    print(f'{k}: {v}')
