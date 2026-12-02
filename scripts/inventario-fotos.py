"""Inventario de las fotos de Valencia: originales (sin miniaturas -NNNxNNN),
md5, tamaño y páginas de Valencia donde salen (heroes.json + html de cada JSON).
Escribe analisis/fotos/inventario-valencia.csv (una fila por archivo) y
analisis/fotos/unicas.json (una entrada por md5).
Uso: python scripts/inventario-fotos.py
"""
import csv, hashlib, json, pathlib, re
from PIL import Image

V = pathlib.Path('D:/web/pintor-valencia/pintor-valencia')
UP = V / 'public' / 'wp-content' / 'uploads'
SAL = pathlib.Path(__file__).resolve().parent.parent / 'analisis' / 'fotos'
MINI = re.compile(r'-\d+x\d+\.\w+$')
EXT = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}

usos = {}
heroes = json.loads((V / 'src/data/heroes.json').read_text(encoding='utf-8'))
for url, h in heroes.items():
    if isinstance(h, dict) and h.get('imagen'):
        usos.setdefault(h['imagen'].split('/uploads/')[-1], set()).add(url + ' (cabecera)')
for f in (V / 'src/content/pages').glob('*.json'):
    d = json.loads(f.read_text(encoding='utf-8'))
    for campo in (d.get('html') or '', d.get('hero') or '', d.get('imagenPrincipal') or ''):
        for r in re.findall(r'/wp-content/uploads/([^"\s,)]+)', campo):
            r = MINI.sub(lambda m: '.' + m.group(0).rsplit('.', 1)[1], r)
            usos.setdefault(r, set()).add(d['url'])

filas, grupos = [], {}
for p in sorted(UP.rglob('*')):
    if not p.is_file() or p.suffix.lower() not in EXT or MINI.search(p.name):
        continue
    rel = p.relative_to(UP).as_posix()
    md5 = hashlib.md5(p.read_bytes()).hexdigest()
    try:
        w, h = Image.open(p).size
    except Exception:
        w = h = 0
    paginas = sorted(usos.get(rel, []))
    filas.append([rel, md5, w, h, p.stat().st_size, len(paginas), ' | '.join(paginas)])
    g = grupos.setdefault(md5, {'md5': md5, 'archivos': [], 'ancho': w, 'alto': h, 'paginas': set()})
    g['archivos'].append(rel)
    g['paginas'].update(paginas)

with open(SAL / 'inventario-valencia.csv', 'w', newline='', encoding='utf-8') as f:
    c = csv.writer(f)
    c.writerow(['archivo_valencia', 'md5', 'ancho', 'alto', 'bytes', 'n_paginas', 'paginas_valencia'])
    c.writerows(filas)
unicas = sorted(grupos.values(), key=lambda g: g['archivos'][0])
for g in unicas:
    g['paginas'] = sorted(g['paginas'])
(SAL / 'unicas.json').write_text(json.dumps(unicas, ensure_ascii=False, indent=1), encoding='utf-8')
rep = sorted(unicas, key=lambda g: -len(g['archivos']))[:8]
print(f'{len(filas)} originales, {len(unicas)} fotos distintas (md5)')
print('más repetidas:', [(len(g["archivos"]), g['archivos'][0]) for g in rep])
from collections import Counter
print('tamaños:', Counter(f'{g["ancho"]}x{g["alto"]}' for g in unicas).most_common(10))
print('sin uso en Valencia:', sum(1 for g in unicas if not g['paginas']))
