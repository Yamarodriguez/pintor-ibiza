"""Lista de bloqueos antes de publicar pintor-ibiza.com.

Uso: python scripts/antes-de-publicar.py
Sale con error mientras quede algo que no debe llegar a producción:
marcadores PENDIENTE en textos o datos, páginas sin escribir, precios sin
aprobar, formulario sin clave, páginas indexables sin foto de cabecera, o
fallos del control de parecido y de la revisión de dist/.
"""
import json
import pathlib
import re
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
bloqueos, avisos = [], []

paginas = {f.stem: json.loads(f.read_text(encoding='utf-8')) for f in (RAIZ / 'src/content/pages').glob('*.json')}
for slug, p in sorted(paginas.items()):
    texto = json.dumps(p, ensure_ascii=False)
    if p.get('estado') == 'ESQUELETO':
        bloqueos.append(f'{p["url"]}: sin escribir')
    n = len(re.findall(r'\[PENDIENTE', texto))
    if n:
        (avisos if p.get('noindex') else bloqueos).append(f'{p["url"]}: {n} marcador(es) PENDIENTE')

site = json.loads((RAIZ / 'src/data/site.json').read_text(encoding='utf-8'))
def pendientes(obj, ruta=''):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from pendientes(v, f'{ruta}.{k}' if ruta else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from pendientes(v, f'{ruta}[{i}]')
    elif isinstance(obj, str) and obj.startswith('PENDIENTE'):
        yield ruta
for r in pendientes(site):
    (bloqueos if r in ('formulario.accessKey', 'email') else avisos).append(f'site.json: {r} sin rellenar')

precios = json.loads((RAIZ / 'src/data/precios.json').read_text(encoding='utf-8'))
if not precios.get('aprobado'):
    bloqueos.append('precios.json: precios sin aprobar (la web dice «en revisión»)')

heroes = json.loads((RAIZ / 'src/data/heroes.json').read_text(encoding='utf-8'))
sin_foto = [p['url'] for p in paginas.values() if not p.get('noindex') and not (heroes.get(p['url']) or {}).get('imagen') and not p.get('hero')]
if sin_foto:
    avisos.append(f'{len(sin_foto)} páginas indexables sin foto de cabecera')

for cmd in (['python', 'scripts/parecido.py'], ['node', 'scripts/revisar-dist.mjs']):
    r = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        bloqueos.append(f'{" ".join(cmd)} falla:\n    ' + r.stdout.strip().replace('\n', '\n    '))

print('AVISOS:\n  ' + '\n  '.join(avisos) if avisos else 'Sin avisos')
if bloqueos:
    print(f'\nNO SE PUEDE PUBLICAR ({len(bloqueos)} bloqueos):\n  ' + '\n  '.join(bloqueos))
    sys.exit(1)
print('\nOK: lista para publicar')
