"""Control de parecido entre páginas (lección de Valencia: nada de contenido escalado).

Para cada par de páginas ya escritas (estado distinto de ESQUELETO) calcula el
porcentaje de frases de 5 palabras de la página más corta que también salen en
la otra (texto visible: entradilla, cuerpo y preguntas). Ningún par puede pasar
del 4 %. Comprueba también que no se repita ninguna pregunta frecuente, meta
descripción, meta título ni H1 en toda la web.

Uso: python scripts/parecido.py          (sale con error si algo falla)
"""
import itertools
import json
import pathlib
import re
import sys
import unicodedata

LIMITE = 4.0
N = 5


def normal(t):
    t = re.sub(r'<!--.*?-->', ' ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = unicodedata.normalize('NFD', t.lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return re.findall(r'[a-z0-9€]+', t)


def tejas(p):
    texto = ' '.join([p.get('entradilla') or '', p.get('html') or '']
                     + [f['pregunta'] + ' ' + f['respuesta'] for f in p.get('faq', [])])
    w = normal(texto)
    return {' '.join(w[i:i + N]) for i in range(len(w) - N + 1)}


def main():
    paginas = [json.loads(f.read_text(encoding='utf-8')) for f in sorted(pathlib.Path('src/content/pages').glob('*.json'))]
    escritas = [p for p in paginas if p.get('estado') != 'ESQUELETO' and not p.get('noindex')]
    errores = []

    t = {p['url']: tejas(p) for p in escritas}
    pares = []
    for a, b in itertools.combinations(escritas, 2):
        ta, tb = t[a['url']], t[b['url']]
        if not ta or not tb:
            continue
        pct = 100 * len(ta & tb) / min(len(ta), len(tb))
        pares.append((pct, a['url'], b['url']))
    pares.sort(reverse=True)
    for pct, a, b in pares[:8]:
        print(f'{pct:5.1f} %  {a}  ~  {b}')
    errores += [f'parecido {pct:.1f} % entre {a} y {b}' for pct, a, b in pares if pct > LIMITE]

    for campo in ('metaDescripcion', 'metaTitulo', 'h1'):
        vistos = {}
        for p in paginas:
            v = (p.get(campo) or '').strip().lower()
            if v and v != 'pendiente':
                if v in vistos:
                    errores.append(f'{campo} repetido: {vistos[v]} y {p["url"]}')
                vistos[v] = p['url']
    vistas = {}
    for p in paginas:
        for f in p.get('faq', []):
            k = ' '.join(normal(f['pregunta']))
            if k in vistas and vistas[k] != p['url']:
                errores.append(f'pregunta repetida en {vistas[k]} y {p["url"]}: {f["pregunta"]}')
            vistas[k] = p['url']

    print(f'{len(escritas)} páginas escritas, {len(pares)} pares comparados')
    if errores:
        print('\n'.join('ERROR: ' + e for e in errores))
        sys.exit(1)
    print('OK: ningún par pasa del 4 % y no hay preguntas, títulos ni descripciones repetidos')


if __name__ == '__main__':
    main()
