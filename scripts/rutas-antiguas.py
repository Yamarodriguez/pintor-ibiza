"""Recrea en public/wp-content/uploads/ las 85 rutas de imagen que tenía indexadas
la web antigua de pintor-ibiza.com (analisis/paso-0-urls-antiguas.md), para que
ninguna dé 404 y Google Imágenes conserve lo que tenía.

- Las 68 que existen con la misma ruta en Valencia se copian tal cual (son la
  misma foto: comprobado por md5 con las copias de la Wayback Machine).
- Las 17 restantes se generan con PIL desde la foto que mejor encaja, en el
  formato y tamaño que indica su nombre. El logo antiguo de Ibiza
  (pintores-en-ibiza.jpg) se ha recuperado de la Wayback Machine.

Deja la lista en analisis/rutas-imagenes-antiguas.csv.
Uso: python scripts/rutas-antiguas.py
"""
import csv
import pathlib
import re
import shutil

from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
VALENCIA = pathlib.Path('D:/web/pintor-valencia/pintor-valencia/public/wp-content/uploads')
DESTINO = RAIZ / 'public' / 'wp-content' / 'uploads'
WAYBACK = RAIZ / 'analisis' / 'wayback'

# Rutas sin equivalente en Valencia -> origen.
SUSTITUTAS = {
    '2023/11/Precio-pintor.jpg': VALENCIA / '2023/11/presupuesto-de-pintor.png',
    '2023/12/pintor-fachada.png': VALENCIA / '2023/11/pintores-de-fachadas.jpg',
    '2023/12/servicios-de-pinturas.jpg': VALENCIA / '2023/12/servicios-de-pintura.jpg',
    '2024/01/Pintor-baratos.jpg': VALENCIA / '2023/11/Pintor.jpg',
    '2024/01/Pintores-Economicos.jpg': VALENCIA / '2023/11/Pintor.jpg',
    '2024/12/pintor-ibiza.webp': VALENCIA / '2023/11/Pintor-Valencia.jpg',
    '2024/12/pintores-en-ibiza.jpg': WAYBACK / '2024_12_pintores-en-ibiza.jpg',
    '2024/12/pintores-en-ibiza-150x150.jpg': WAYBACK / '2024_12_pintores-en-ibiza.jpg',
    '2024/12/pintores-en-ibiza-300x300.jpg': WAYBACK / '2024_12_pintores-en-ibiza.jpg',
    '2024/12/pintores-ibiza.jpg': WAYBACK / '2024_12_pintores-ibiza.jpg',
    '2024/12/pintores-ibiza-150x150.jpg': WAYBACK / '2024_12_pintores-ibiza.jpg',
    '2024/12/pintores-ibiza-300x300.jpg': WAYBACK / '2024_12_pintores-ibiza.jpg',
    '2024/12/pintor-pintores-150x150.webp': WAYBACK / '2024_12_pintor-pintores-300x300.webp',
    '2024/12/pintor-pintores-300x300.webp': WAYBACK / '2024_12_pintor-pintores-300x300.webp',
    '2024/12/pintor-presupuesto-ibiza.webp': VALENCIA / '2023/11/presupuesto-de-pintor.png',
    '2024/12/pintor-contacto-ibiza.webp': VALENCIA / '2023/11/empresa-de-pintores.png',
    '2024/12/tienda-de-pintura-ibiza.webp': VALENCIA / '2023/11/pintores-de-brocha-gorda.jpg',
}

FORMATO = {'.jpg': 'JPEG', '.jpeg': 'JPEG', '.png': 'PNG', '.webp': 'WEBP'}


def rutas_antiguas():
    sitemap = (WAYBACK / 'page-sitemap.xml').read_text(encoding='utf-8')
    rutas = {u.split('/uploads/')[1] for u in re.findall(r'<image:loc>(.*?)</image:loc>', sitemap)}
    for linea in (WAYBACK / 'cdx.txt').read_text(encoding='utf-8').splitlines():
        partes = linea.split()
        if len(partes) > 1 and '/wp-content/uploads/20' in partes[1]:
            rutas.add(partes[1].split('/uploads/')[1].split('?')[0])
    return sorted(rutas)


def generar(origen, destino):
    img = Image.open(origen)
    talla = re.search(r'-(\d+)x(\d+)\.\w+$', destino.name)
    if talla:
        an, al = int(talla.group(1)), int(talla.group(2))
        img = img.convert('RGBA' if destino.suffix == '.png' else 'RGB')
        # Recorte centrado al tamaño exacto, como hacía WordPress.
        escala = max(an / img.width, al / img.height)
        img = img.resize((round(img.width * escala), round(img.height * escala)), Image.LANCZOS)
        x, y = (img.width - an) // 2, (img.height - al) // 2
        img = img.crop((x, y, x + an, y + al))
    formato = FORMATO[destino.suffix.lower()]
    if formato in ('JPEG',):
        img = img.convert('RGB')
    img.save(destino, formato, quality=85)


def main():
    filas = []
    for ruta in rutas_antiguas():
        destino = DESTINO / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        if (VALENCIA / ruta).exists():
            shutil.copy2(VALENCIA / ruta, destino)
            filas.append((ruta, 'copia', f'valencia:{ruta}'))
        elif ruta in SUSTITUTAS:
            origen = SUSTITUTAS[ruta]
            if origen.parent == WAYBACK and origen.suffix == destino.suffix and '-' not in destino.stem.split('ibiza')[-1]:
                shutil.copy2(origen, destino)
            else:
                generar(origen, destino)
            etiqueta = 'wayback' if origen.parent == WAYBACK else 'valencia'
            filas.append((ruta, 'generada', f'{etiqueta}:{origen.name if etiqueta == "wayback" else origen.relative_to(VALENCIA).as_posix()}'))
        else:
            raise SystemExit(f'Sin origen para {ruta}')
    with open(RAIZ / 'analisis' / 'rutas-imagenes-antiguas.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['ruta_antigua', 'como', 'origen'])
        w.writerows(filas)
    copias = sum(1 for f in filas if f[1] == 'copia')
    print(f'{len(filas)} rutas: {copias} copiadas de Valencia, {len(filas) - copias} generadas')


if __name__ == '__main__':
    main()
