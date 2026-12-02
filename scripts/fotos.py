"""Prepara las fotos propias (de la web de Valencia) para Ibiza.

- Convierte a WebP con nombre de Ibiza las fotos limpias elegidas en
  analisis/fotos/plan-fotos.md, sin ampliar nunca una foto pequeña.
  Si la foto mide 800 px o más, crea además una variante estrecha de 600 px.
- Rellena src/data/fotos.json (lo que insertan los marcadores <!--foto:ID-->),
  con un alt por página, y las cabeceras de src/data/heroes.json.
- Escribe analisis/fotos-valencia-a-ibiza.csv con TODAS las fotos de Valencia:
  las usadas (nombre nuevo, páginas y alt) y las descartadas (motivo).

Uso: python scripts/fotos.py
"""
import csv
import glob
import json
import pathlib
import re

from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
UP = pathlib.Path('D:/web/pintor-valencia/pintor-valencia/public/wp-content/uploads')
IMG = RAIZ / 'public' / 'img'
ANCHO_MAX = 1200
ESTRECHA = 600

# ID: (nombre de Ibiza, {página: alt}). Los alt describen lo que se ve: el
# trabajo de la foto no se hizo en Ibiza y no se dice que sí.
USADAS = {
    'F001': ('quitar-gotele-ibiza', {
        '/': 'Espátula retirando el gotelé de una pared',
        '/quitar-gotele-alisar-paredes/': 'Espátula ancha retirando el gotelé de una pared blanca para dejarla lisa'}),
    'F002': ('impermeabilizacion-cubierta-ibiza', {
        '/': 'Rodillo de pértiga impermeabilizando una cubierta plana',
        '/impermeabilizaciones/': 'Operario impermeabilizando una cubierta plana con rodillo de pértiga y pintura blanca'}),
    'F003': ('pintor-paredes-techos-ibiza', {
        '/pintor-de-paredes-y-techos/': 'Pintor de paredes y techos cubriendo con rodillo una pared azul claro con pintura blanca'}),
    'F004': ('pintor-industrial-ibiza', {
        '/': 'Pintor industrial pulverizando pintura desde una plataforma elevadora',
        '/pintores-industriales/': 'Pintor industrial en plataforma elevadora pulverizando pintura blanca sobre una estructura metálica'}),
    'F006': ('pladur-ibiza', {
        '/': 'Tabique de pladur con hornacinas en un salón en obra',
        '/pladur/': 'Salón en obra con tabique de pladur con hornacinas y techo con foseado para luz',
        '/remodelaciones-reformas-proyectos/': 'Reforma de un salón con un tabique nuevo con hornacinas, listo para pintar'}),
    'F007': ('alisado-paredes-ibiza', {
        '/quitar-gotele-alisar-paredes/': 'Mano con guante pasando la llana de alisar por una pared lisa de color gris claro',
        '/microcemento/': 'Llana extendiendo una capa fina de revestimiento gris sobre una superficie lisa'}),
    'F008': ('diseno-3d-pintura-ibiza', {
        '/diseno-3d/': 'Diseño 3D de una casa moderna de dos plantas iluminada al anochecer'}),
    'F009': ('pintores-particulares-ibiza', {
        '/': 'Pintor para particulares removiendo la pintura sobre un plástico que protege el suelo',
        '/pintores-particulares/': 'Pintor arrodillado sobre un plástico protector removiendo la pintura antes de empezar',
        '/empresa/': 'Pintor con mono azul preparando la pintura sobre un plástico que protege el suelo'}),
    'F010': ('pintor-pisos-ibiza', {
        '/': 'Pintor en escalera pintando con rodillo la pared de un local',
        '/pintor-piso/': 'Pintor de pisos subido a una escalera pintando con rodillo una pared gris azulada',
        '/presupuesto/': 'Pintor en una escalera de aluminio con rodillo y cubo de pintura en una vivienda'}),
    'F126': ('escayolista-ibiza', {
        '/': 'Llana dentada sobre una pared de yeso',
        '/escayolista/': 'Escayolista con guante blanco sujetando una llana dentada sobre una pared de yeso',
        '/pintar-reparar-grietas/': 'Mano con guante y llana dentada sobre una pared de yeso preparada para reparar'}),
    'F127': ('barnizado-madera-ibiza', {
        '/': 'Brocha aplicando barniz sobre tablas de madera',
        '/barnizado-de-madera/': 'Brocha aplicando barniz de tono rojizo sobre tablas de madera clara',
        '/lacados/': 'Brocha de mango rojo aplicando acabado sobre tablas de madera'}),
    'F129': ('pintor-mural-ibiza', {
        '/': 'Dormitorio con mural de montañas geométricas',
        '/pintor-mural/': 'Dormitorio con un mural de montañas geométricas en grises y blancos pintado en la pared del cabecero'}),
    'F130': ('carpinteria-exterior-ibiza', {
        '/': 'Brocha con barniz oscuro sobre madera de exterior',
        '/pintura-barcos-carpinteria-exterior/': 'Brocha ancha aplicando barniz oscuro sobre tablas de madera al aire libre',
        '/pintor-muebles/': 'Pintor de muebles barnizando tablas de madera con brocha ancha'}),
    'F132': ('pintores-interiores-ibiza', {
        '/': 'Rodillo pintando de blanco la pared de una vivienda',
        '/pintores-de-interiores/': 'Pintor de interiores pintando de blanco una pared con rodillo de mango azul'}),
    'F133': ('pintor-piscinas-ibiza', {
        '/': 'Piscina vacía a medio pintar de azul',
        '/pintor-piscinas/': 'Piscina vacía con la mitad de las paredes ya pintadas de azul intenso'}),
    'F134': ('apartamento-turistico-ibiza', {
        '/': 'Piso diáfano con paredes y techo blancos y cocina abierta',
        '/pintor-hoteles-apartamentos-turisticos/': 'Apartamento diáfano con paredes y techo blancos y cocina abierta'}),
    'F135': ('pintar-casas-ibiza', {
        '/': 'Casa blanca de dos plantas con tejado de teja y garaje',
        '/casas/': 'Casa de dos plantas con fachada blanca, tejado de teja y puertas de garaje marrones',
        '/pintura-de-exteriores/': 'Fachada blanca de una casa de dos plantas con tejado de teja'}),
    'F136': ('fachadas-ibiza', {
        '/': 'Fachada ocre con balcones de forja y contraventanas',
        '/pintores-de-fachadas/': 'Fachada de edificio en tono ocre con balcones de forja y contraventanas de madera',
        '/pintores-para-comunidades/': 'Edificio de viviendas con fachada ocre y balcones de forja'}),
    'F253': ('fachada-plataforma-elevadora-ibiza', {
        '/': 'Plataforma elevadora junto a la fachada de un edificio de viviendas',
        '/pintores-para-comunidades/': 'Operarios en una plataforma elevadora junto a la fachada blanca de un edificio'}),
    'F254': ('pintor-brocha-gorda-ibiza', {
        '/pintor-de-brocha-gorda/': 'Pintor de brocha gorda pasando el rodillo con pintura blanca por una pared lisa',
        '/baratos/': 'Rodillo pintando de blanco una pared lisa'}),
}

# Cabeceras. Decisión del propietario (2-12-2026): todas las páginas con foto
# de cabecera, sacada de las pocas fotos grandes de Valencia. Cada página
# recibe un recorte distinto (encuadre y zoom), nunca la foto que ya sale en
# su cuerpo, y un alt con lo que se ve más el H1 de la página.
QUE_SE_VE = {
    'F003': 'rodillo pintando de blanco una pared azul claro',
    'F006': 'salón en obra con tabique de pladur con hornacinas',
    'F126': 'mano con guante y llana dentada sobre una pared de yeso',
    'F130': 'brocha aplicando barniz oscuro sobre tablas de madera',
    'F132': 'rodillo de mango azul pintando de blanco una pared',
    'F254': 'rodillo de mango azul pintando de blanco una pared lisa',
    'F008': 'diseño 3D de una casa moderna iluminada al anochecer',
}
PORTADA = ('/', 'F003', 'pintor-ibiza-portada', 'Pintor en Ibiza pasando el rodillo con pintura blanca sobre una pared azul claro')
GENERAL = ['F003', 'F132', 'F254']
TEMAS = [
    (r'^(pladur|remodelaciones|pintor-hoteles|pintor-villas|mantenimiento|suelos-epoxi|pintar-suelo|tratamiento-humedades)', ['F006'] + GENERAL),
    (r'^(escayolista|pintar-reparar-grietas|quitar-gotele|pintura-decorativa|pintar-molduras|microcemento|impermeabilizaciones)', ['F126'] + GENERAL),
    (r'^(barnizado|lacados|pintura-barcos|pintor-muebles|pintar-puerta|pintar-porton|pintar-rejas|pintar-barandilla|pintura-de-exteriores)', ['F130'] + GENERAL),
    (r'^diseno-3d$', ['F008']),
]
ENCUADRES = [(1.0, .5, .5), (.85, .2, .3), (.85, .8, .7), (.75, .5, .2), (.75, .3, .8), (.7, .7, .4),
             (.92, .4, .6), (.8, .6, .1), (.8, .1, .9), (.7, .9, .9), (.65, .4, .5), (.88, .65, .35)]


def slug_texto(t):
    import unicodedata
    t = unicodedata.normalize('NFD', t.lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def recorte(img, n):
    """Encuadre n-ésimo en proporción 1792:1024, sin ampliar."""
    r = 1792 / 1024
    s, px, py = ENCUADRES[n % len(ENCUADRES)]
    base_w = min(img.width, img.height * r)
    if base_w < 1500:  # fotos cuadradas de 1024 px: poco zoom para no quedarse en nada
        s = max(s, .9)
    cw = round(base_w * s); ch = round(cw / r)
    x = round((img.width - cw) * px); y = round((img.height - ch) * py)
    c = img.crop((x, y, x + cw, y + ch))
    if c.width > 1792:
        c = c.resize((1792, 1024), Image.LANCZOS)
    return c


def asignar_cabeceras():
    zonas = json.loads((RAIZ / 'src/data/zonas.json').read_text(encoding='utf-8'))['zonas']
    paginas = [json.loads(f.read_text(encoding='utf-8')) for f in sorted((RAIZ / 'src/content/pages').glob('*.json'))]
    salida, cuenta = [PORTADA], {}
    for p in paginas:
        if p.get('noindex') or p['url'] == '/':
            continue
        slug = p['slug']
        en_cuerpo = set(re.findall(r'<!--foto:(F\d+)-->', p.get('html', '')))
        prefs = next((ids for pat, ids in TEMAS if re.search(pat, slug)), GENERAL)
        prefs = [f for f in prefs if f not in en_cuerpo] or [f for f in GENERAL if f not in en_cuerpo]
        fid = min(prefs, key=lambda f: (cuenta.get(f, 0), prefs.index(f))) if prefs[0] in GENERAL else prefs[0]
        cuenta[fid] = cuenta.get(fid, 0) + 1
        familia, _, clave = slug.partition('-')
        if slug in zonas:
            nombre = 'pintores-' + slug_texto(zonas[slug]['oficial'])
        elif familia in ('fachadas', 'pladur', 'escayolista') and clave in zonas:
            nombre = f'{familia}-' + slug_texto(zonas[clave]['oficial'])
        else:
            nombre = slug + '-en-ibiza'
        alt = f"{p['h1'].split(':')[0]}: {QUE_SE_VE[fid]}"
        salida.append((p['url'], fid, nombre, alt))
    return salida


def guardar(img, nombre):
    ruta = IMG / f'{nombre}.webp'
    img.save(ruta, 'WEBP', quality=82, method=6)
    return f'/img/{nombre}.webp'


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    unicas = {g['id']: g for g in json.loads((RAIZ / 'analisis/fotos/unicas.json').read_text(encoding='utf-8'))}
    desc = {x['id']: x for f in sorted(glob.glob(str(RAIZ / 'analisis/fotos/descripciones-*.json')))
            for x in json.loads(pathlib.Path(f).read_text(encoding='utf-8'))}

    fotos = {'_nota': 'Generado por scripts/fotos.py. Fotos que los textos insertan con <!--foto:ID-->; alt por página.'}
    for fid, (nombre, alts) in USADAS.items():
        img = Image.open(UP / unicas[fid]['archivos'][0]).convert('RGB')
        if img.width > ANCHO_MAX:
            img = img.resize((ANCHO_MAX, round(img.height * ANCHO_MAX / img.width)), Image.LANCZOS)
        entrada = {'src': guardar(img, nombre), 'ancho': img.width, 'alto': img.height,
                   'alt': next(iter(alts.values())), 'alts': alts}
        if img.width >= 800:
            e = img.resize((ESTRECHA, round(img.height * ESTRECHA / img.width)), Image.LANCZOS)
            entrada.update({'estrecha': guardar(e, f'{nombre}-{ESTRECHA}'), 'anchoEstrecha': ESTRECHA})
        fotos[fid] = entrada
    (RAIZ / 'src/data/fotos.json').write_text(json.dumps(fotos, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    heroes = {'_nota': 'Generado por scripts/fotos.py: cabecera de cada página (recorte propio por página).'}
    usos_cabecera = {}
    for n, (url, fid, nombre, alt) in enumerate(asignar_cabeceras()):
        img = Image.open(UP / unicas[fid]['archivos'][0]).convert('RGB')
        c = recorte(img, n if url != '/' else 0)
        src = guardar(c, nombre)
        e = c.resize((c.width // 2, c.height // 2), Image.LANCZOS)
        heroes[url] = {'imagen': src, 'ancho': c.width, 'alto': c.height,
                       'estrecha': guardar(e, f'{nombre}-{e.width}'), 'anchoEstrecha': e.width,
                       'alt': alt, 'origen': fid}
        usos_cabecera.setdefault(fid, []).append(url)
    (RAIZ / 'src/data/heroes.json').write_text(json.dumps(heroes, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    banner = re.compile(r'(ESCAYOLISTA|PLADUR|FACHADAS|PINTOR(ES)?)\b', re.I)
    usos = {fid: list(alts) for fid, (_, alts) in USADAS.items()}
    for fid, urls in usos_cabecera.items():
        usos.setdefault(fid, []).extend(u + ' (cabecera)' for u in urls)
    filas = []
    for fid, g in unicas.items():
        d = desc.get(fid, {})
        if fid in usos:
            nombre = USADAS[fid][0] if fid in USADAS else '(recortes de cabecera)'
            alts = USADAS.get(fid, ('', {}))[1]
            estado, motivo = 'usada', ''
            paginas = ' | '.join(usos[fid])
            alt = ' | '.join(alts.values()) or QUE_SE_VE.get(fid, '')
        else:
            nombre = paginas = alt = ''
            estado = 'sin usar'
            t = d.get('texto_visible', '')
            if 'Valencia.com' in t:
                motivo = 'logo con el texto Pintor-Valencia.com'
            elif d.get('aviso') and banner.search(t):
                motivo = 'franja de texto con un pueblo de Valencia; sin ella es F003, F006 o F126, ya usadas'
            elif t and not d.get('aviso'):
                motivo = f'la misma foto que F003 con el rótulo «{t}»: sería repetirla'
            else:
                motivo = d.get('aviso') or 'sin página adecuada'
        for archivo in g['archivos']:
            filas.append([archivo, g['md5'], fid, estado, nombre if nombre.startswith('(') else (nombre and f'{nombre}.webp'), paginas, alt, motivo])
    with open(RAIZ / 'analisis/fotos-valencia-a-ibiza.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['archivo_valencia', 'md5', 'id', 'estado', 'nombre_ibiza', 'paginas_ibiza', 'alt', 'motivo_si_no_se_usa'])
        w.writerows(filas)
    usadas = sum(1 for g in unicas if g in usos)
    print(f'{len(USADAS)} fotos en el cuerpo, {sum(map(len, usos_cabecera.values()))} cabeceras {dict((k, len(v)) for k, v in usos_cabecera.items())}; {usadas} de {len(unicas)} fotos distintas usadas')


if __name__ == '__main__':
    main()
