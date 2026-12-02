"""Vuelca una tanda de textos (analisis/tandas/tanda-N.txt) en src/content/pages.

Uso: python scripts/tanda.py analisis/tandas/tanda-1.txt

Formato de cada página:
  === slug
  title: meta título (opcional, máx. 60)        h1: H1 (opcional)
  entradilla: texto bajo el H1                  desc: meta descripción (máx. 160)
  ## H2   ### H3   - lista   texto = párrafo
  ?? pregunta            (la respuesta va en la línea siguiente)
  @precios:grupo         tabla de src/data/precios.json (vivienda, pintor, trabajos)
  @foto:F003             foto de src/data/fotos.json
  @servicios  @zonas     listas generadas desde los datos
  @formulario            sitio del formulario (solo portada)
En línea: **negrita** y [texto](/url/). Las preguntas van en el último «##».
URL, slug y foto de cabecera no se tocan.
"""
import html
import json
import pathlib
import re
import sys

PAGINAS = pathlib.Path('src/content/pages')
PROHIBIDAS = re.compile(r'valencia|(?<!des )(?<!des-)\btorrent\b|gand[ií]a|alzira|valencian', re.I)  # «Port des Torrent» es de Ibiza


def linea(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)


def plano(t):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t).replace('**', '')


def componer(lineas):
    secciones, faq, lista, cola = [[]], [], [], []

    def cierra():
        if lista:
            secciones[-1].append('<ul>' + ''.join(f'<li>{linea(x)}</li>' for x in lista) + '</ul>')
            lista.clear()

    lineas = [l.strip() for l in lineas if l.strip()]
    i = 0
    while i < len(lineas):
        l = lineas[i]
        i += 1
        if l.startswith('- '):
            lista.append(l[2:])
            continue
        cierra()
        if l.startswith('?? '):
            faq.append((l[3:], lineas[i]))
            i += 1
        elif l.startswith('### '):
            secciones[-1].append(f'<h3>{linea(l[4:])}</h3>')
        elif l.startswith('## '):
            secciones.append([f'<h2>{linea(l[3:])}</h2>'])
        elif l.startswith('@precios:'):
            secciones[-1].append(f'<!--precios:{l[9:]}-->')
        elif l.startswith('@foto:'):
            secciones[-1].append(f'<!--foto:{l[6:]}-->')
        elif l == '@servicios':
            secciones[-1].append('<!--bloque:servicios-->')
        elif l == '@zonas':
            secciones[-1].append('<!--bloque:zonas-->')
        elif l == '@formulario':
            secciones.append(['<!--formulario-->'])
        else:
            secciones[-1].append(f'<p>{linea(l)}</p>')
    cierra()

    salida, n = [], 0
    for s in secciones:
        if not s:
            continue
        if s == ['<!--formulario-->']:
            salida.append(s[0])
            continue
        clase = 'seccion seccion--alt' if n % 2 else 'seccion'
        n += 1
        acordeon = ''
        if s is secciones[-1] and faq:
            acordeon = '<div class="acordeon">' + ''.join(
                f'<details class="pregunta"><summary>{html.escape(p, quote=False)}</summary>'
                f'<div class="pregunta__resp"><p>{linea(r)}</p></div></details>' for p, r in faq) + '</div>'
        salida.append(f'<section class="{clase}"><div class="contenedor"><div class="prosa">{"".join(s)}</div>'
                      f'{acordeon}</div></section>')
    return '\n'.join(salida), [{'pregunta': p, 'respuesta': plano(r)} for p, r in faq]


def main(origen):
    texto = pathlib.Path(origen).read_text(encoding='utf-8')
    tanda = pathlib.Path(origen).stem
    for bloque in re.split(r'^=== ', texto, flags=re.M)[1:]:
        lineas = bloque.split('\n')
        slug = lineas[0].strip()
        ruta = PAGINAS / f'{slug}.json'
        d = json.loads(ruta.read_text(encoding='utf-8'))
        cuerpo = []
        for l in lineas[1:]:
            for campo, clave in (('title: ', 'metaTitulo'), ('h1: ', 'h1'), ('desc: ', 'metaDescripcion')):
                if l.startswith(campo):
                    d[clave] = l[len(campo):].strip()
                    break
            else:
                if l.startswith('entradilla: '):
                    d['entradilla'] = linea(l[12:].strip())
                else:
                    cuerpo.append(l)
        d['html'], d['faq'] = componer(cuerpo)
        d['estado'] = f'BORRADOR {tanda}'
        assert len(d['metaDescripcion']) <= 160, (slug, 'desc', len(d['metaDescripcion']))
        assert len(d['metaTitulo']) <= 60, (slug, 'title', len(d['metaTitulo']))
        assert d.get('noindex') or len(d['faq']) >= 3, (slug, 'faltan preguntas')
        todo = json.dumps(d, ensure_ascii=False)
        assert not PROHIBIDAS.search(todo), (slug, 'nombra Valencia', PROHIBIDAS.search(todo).group(0))
        ruta.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        palabras = len(re.sub('<[^>]+>', ' ', d['html']).split())
        print(f'{slug}: {palabras} palabras, {len(d["faq"])} preguntas, title {len(d["metaTitulo"])}, desc {len(d["metaDescripcion"])}')


if __name__ == '__main__':
    main(sys.argv[1])
