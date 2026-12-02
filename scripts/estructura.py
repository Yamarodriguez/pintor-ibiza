"""Fuente única de la estructura de pintor-ibiza.com (aprobada el 1-12-2026).

Genera src/data/site.json, menu.json y zonas.json, y crea el esqueleto JSON de cada
página que todavía no exista en src/content/pages/. NUNCA sobrescribe una página ya
creada: los textos se escriben por tandas y no se pierden al volver a ejecutarlo.
heroes.json solo se crea si no existe (lo rellena el paso de fotos).

Uso: python scripts/estructura.py
"""
import json
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DATOS = RAIZ / 'src' / 'data'
PAGINAS = RAIZ / 'src' / 'content' / 'pages'
DOMINIO = 'https://pintor-ibiza.com'
PENDIENTE = 'PENDIENTE'

# --------------------------------------------------------------------------
# Servicios: (url, texto del menú, H1, palabra clave). Agrupados como el menú.
# --------------------------------------------------------------------------
SERVICIOS = [
    ('Viviendas', True, [
        ('/pintor-piso/', 'Pintar pisos', 'Pintor de pisos en Ibiza', 'pintor pisos ibiza'),
        ('/casas/', 'Pintar casas y chalets', 'Pintar casas y chalets en Ibiza', 'pintar casa ibiza'),
        ('/pintores-de-interiores/', 'Pintura de interiores', 'Pintores de interiores en Ibiza', 'pintor interiores ibiza'),
        ('/pintor-de-paredes-y-techos/', 'Paredes y techos', 'Pintor de paredes y techos en Ibiza', 'pintar paredes y techos ibiza'),
        ('/pintores-particulares/', 'Pintores para particulares', 'Pintores para particulares en Ibiza', 'pintores particulares ibiza'),
        ('/pintar-bano/', 'Pintar baños', 'Pintar el baño en Ibiza', 'pintar baño ibiza'),
    ]),
    ('Ibiza: turismo y casa payesa', True, [
        ('/encalado-casas-payesas/', 'Encalado de casas payesas', 'Encalado y pintura a la cal de casas payesas en Ibiza', 'encalado casa payesa ibiza'),
        ('/pintor-villas-alquiler-turistico/', 'Villas y alquiler turístico', 'Pintor de villas y casas de alquiler turístico en Ibiza', 'pintor villas ibiza'),
        ('/pintor-hoteles-apartamentos-turisticos/', 'Hoteles y apartamentos', 'Pintor de hoteles y apartamentos turísticos en Ibiza', 'pintor hoteles ibiza'),
        ('/pintura-barcos-carpinteria-exterior/', 'Carpintería exterior y salitre', 'Pintura de carpintería exterior expuesta al salitre en Ibiza', 'pintura salitre ibiza'),
        ('/mantenimiento-pintura-temporada/', 'Mantenimiento entre temporadas', 'Mantenimiento de pintura entre temporadas en Ibiza', 'mantenimiento pintura ibiza'),
    ]),
    ('Edificios y empresas', True, [
        ('/pintores-para-comunidades/', 'Comunidades de propietarios', 'Pintores para comunidades de propietarios en Ibiza', 'pintores comunidades ibiza'),
        ('/pintores-de-fachadas/', 'Fachadas', 'Pintores de fachadas en Ibiza', 'pintor fachadas ibiza'),
        ('/pintura-de-exteriores/', 'Pintura de exteriores', 'Pintura de exteriores en Ibiza: terrazas, muros y pérgolas', 'pintura exteriores ibiza'),
        ('/pintores-para-empresas/', 'Empresas, locales y oficinas', 'Pintores para empresas, locales y oficinas en Ibiza', 'pintores empresas ibiza'),
        ('/pintores-industriales/', 'Pintura industrial', 'Pintores industriales en Ibiza', 'pintor industrial ibiza'),
        ('/suelos-epoxi-garajes/', 'Suelos epoxi para garajes', 'Suelos epoxi para garajes en Ibiza', 'suelo epoxi ibiza'),
    ]),
    ('Acabados', True, [
        ('/quitar-gotele-alisar-paredes/', 'Quitar gotelé y alisar', 'Quitar gotelé y alisar paredes en Ibiza', 'quitar gotele ibiza'),
        ('/pintura-decorativa-estucos/', 'Estucos y pintura decorativa', 'Estucos y pintura decorativa en Ibiza', 'estucos ibiza'),
        ('/empapelado-papel-pintado/', 'Papel pintado', 'Empapelado y papel pintado en Ibiza', 'papel pintado ibiza'),
        ('/barnizado-de-madera/', 'Barnizado de madera', 'Barnizado de madera en Ibiza', 'barnizar madera ibiza'),
        ('/lacados/', 'Lacados', 'Lacado de puertas y muebles en Ibiza', 'lacado puertas ibiza'),
        ('/microcemento/', 'Microcemento', 'Microcemento en Ibiza', 'microcemento ibiza'),
        ('/pintura-ecologica-antibacteriana/', 'Pintura ecológica', 'Pintura ecológica y antibacteriana en Ibiza', 'pintura ecologica ibiza'),
        ('/pintor-mural/', 'Murales', 'Pintor de murales en Ibiza', 'pintor mural ibiza'),
        ('/diseno-3d/', 'Diseño 3D', 'Diseño 3D de pintura para tu casa en Ibiza', 'diseño 3d pintura ibiza'),
    ]),
    ('Reparación y especialidades', True, [
        ('/tratamiento-humedades-moho/', 'Humedades y moho', 'Tratamiento de humedades y moho en Ibiza', 'humedades ibiza'),
        ('/impermeabilizaciones/', 'Impermeabilizaciones', 'Impermeabilizaciones en Ibiza', 'impermeabilizacion ibiza'),
        ('/pintar-reparar-grietas/', 'Reparar grietas', 'Reparar grietas y pintar en Ibiza', 'reparar grietas ibiza'),
        ('/pladur/', 'Pladur', 'Pladur en Ibiza: tabiques, techos y trasdosados', 'pladur ibiza'),
        ('/escayolista/', 'Escayola', 'Escayolista en Ibiza: techos y molduras de escayola', 'escayolista ibiza'),
        ('/pintor-piscinas/', 'Piscinas', 'Pintor de piscinas en Ibiza', 'pintar piscina ibiza'),
    ]),
    ('Carpintería, metal y pequeños trabajos', False, [
        ('/pintor-muebles/', 'Muebles', 'Pintor de muebles en Ibiza', 'pintar muebles ibiza'),
        ('/pintar-puerta/', 'Puertas', 'Pintar puertas en Ibiza', 'pintar puertas ibiza'),
        ('/pintar-porton/', 'Portones', 'Pintar portones en Ibiza', 'pintar porton ibiza'),
        ('/pintar-rejas/', 'Rejas', 'Pintar rejas en Ibiza', 'pintar rejas ibiza'),
        ('/pintar-barandilla/', 'Barandillas', 'Pintar barandillas en Ibiza', 'pintar barandilla ibiza'),
        ('/pintar-suelo/', 'Suelos', 'Pintar suelos en Ibiza', 'pintar suelo ibiza'),
        ('/pintar-molduras-zocalos/', 'Molduras y zócalos', 'Pintar molduras y zócalos en Ibiza', 'pintar molduras ibiza'),
    ]),
    ('Otros trabajos', False, [
        ('/remodelaciones-reformas-proyectos/', 'Reformas', 'Reformas y remodelaciones en Ibiza', 'reformas ibiza'),
        ('/pintor-de-brocha-gorda/', 'Pintor de brocha gorda', 'Pintor de brocha gorda en Ibiza', 'pintor brocha gorda ibiza'),
    ]),
]

# --------------------------------------------------------------------------
# Zonas. Clave = slug de la página de pintores. nombre = el que se busca (H1);
# oficial = nombre oficial en catalán (cuerpo y schema).
# --------------------------------------------------------------------------
MUNICIPIOS = [
    # clave, nombre buscado, oficial, localidades
    ('ibiza-ciudad', 'Ibiza ciudad', 'Eivissa', [
        ('dalt-vila', 'Dalt Vila', 'Dalt Vila'),
        ('la-marina-sa-penya', 'La Marina y Sa Penya', 'sa Marina i sa Penya'),
        ('figueretes', 'Figueretes', 'Ses Figueretes'),
        ('es-viver', 'Es Viver', 'Es Viver'),
        ('talamanca', 'Talamanca', 'Talamanca'),
    ]),
    ('santa-eulalia', 'Santa Eulalia', 'Santa Eulària des Riu', [
        ('jesus', 'Jesús', 'Jesús'),
        ('puig-den-valls', "Puig d'en Valls", "Puig d'en Valls"),
        ('sant-carles', 'Sant Carles', 'Sant Carles de Peralta'),
        ('santa-gertrudis', 'Santa Gertrudis', 'Santa Gertrudis de Fruitera'),
        ('es-canar', 'Es Canar', 'Es Canar'),
        ('cala-llonga', 'Cala Llonga', 'Cala Llonga'),
        ('roca-llisa', 'Roca Llisa', 'Sa Roca Llisa'),
    ]),
    ('sant-josep', 'Sant Josep', 'Sant Josep de sa Talaia', [
        ('playa-den-bossa', "Playa d'en Bossa", "Platja d'en Bossa"),
        ('cala-de-bou', 'Cala de Bou', 'Cala de Bou'),
        ('sant-jordi', 'Sant Jordi', 'Sant Jordi de ses Salines'),
        ('cala-vedella', 'Cala Vedella', 'Cala Vedella'),
        ('cala-tarida', 'Cala Tarida', 'Cala Tarida'),
        ('es-cubells', 'Es Cubells', 'Es Cubells'),
        ('sant-francesc', 'Sant Francesc', "Sant Francesc de s'Estany"),
    ]),
    ('san-antonio', 'San Antonio', 'Sant Antoni de Portmany', [
        ('sant-rafel', 'Sant Rafel', 'Sant Rafel de sa Creu'),
        ('santa-agnes', 'Santa Agnès', 'Santa Agnès de Corona'),
        ('sant-mateu', 'Sant Mateu', "Sant Mateu d'Albarca"),
        ('buscastell', 'Buscastell', 'Buscastell'),
    ]),
    ('sant-joan-de-labritja', 'Sant Joan de Labritja', 'Sant Joan de Labritja', [
        ('sant-miquel', 'Sant Miquel', 'Sant Miquel de Balansat'),
        ('sant-llorenc', 'Sant Llorenç', 'Sant Llorenç de Balàfia'),
        ('portinatx', 'Portinatx', 'Portinatx'),
        ('sant-vicent', 'Sant Vicent de sa Cala', 'Sant Vicent de sa Cala'),
        ('cala-de-sant-vicent', 'Cala de Sant Vicent', 'Cala de Sant Vicent'),
    ]),
]

FAMILIAS_MUNICIPIO = ['pintores', 'fachadas', 'escayola', 'pladur']
# Localidades grandes con página propia de pladur y escayola (decisión del
# propietario del 2-12-2026: solo las de más población, no todas).
LOCALIDADES_CON_PLADUR_ESCAYOLA = ['cala-de-bou', 'jesus', 'sant-jordi', 'puig-den-valls', 'sant-carles', 'playa-den-bossa']
FAMILIAS_LOCALIDAD_GRANDE = ['pintores', 'escayola', 'pladur']
PREFIJO = {'fachadas': 'fachadas-', 'escayola': 'escayolista-', 'pladur': 'pladur-'}
TEXTO_FAMILIA = {
    'fachadas': ('Fachadas en {n}', 'Pintores de fachadas en {n}', 'pintor fachadas {k}'),
    'escayola': ('Escayolista en {n}', 'Escayolista en {n}', 'escayolista {k}'),
    'pladur': ('Pladur en {n}', 'Pladur en {n}', 'pladur {k}'),
}

# --------------------------------------------------------------------------
# Páginas sueltas: (url, slug, titulo, h1, palabra clave, noindex)
# --------------------------------------------------------------------------
GENERALES = [
    ('/', 'home', 'Pintor Ibiza', 'Pintor en Ibiza: casas, villas, fachadas y comunidades', 'pintor ibiza', False),
    ('/empresa/', 'empresa', 'Empresa', 'Empresa de pintores en Ibiza', 'empresa de pintores ibiza', False),
    ('/presupuesto/', 'presupuesto', 'Presupuesto', 'Presupuesto de pintor en Ibiza, gratis y sin compromiso', 'presupuesto pintor ibiza', False),
    ('/contacto/', 'contacto', 'Contacto', 'Contacto: pintor en Ibiza', 'contacto pintor ibiza', False),
    ('/precio/', 'precio', 'Precios', 'Precio de pintor en Ibiza', 'precio pintor ibiza', False),
    ('/cuanto-cobra-un-pintor/', 'cuanto-cobra-un-pintor', 'Cuánto cobra un pintor', '¿Cuánto cobra un pintor en Ibiza?', 'cuanto cobra un pintor en ibiza', False),
    ('/baratos/', 'baratos', 'Pintores baratos', 'Pintores baratos en Ibiza', 'pintores baratos ibiza', False),
    ('/tienda-pinturas/', 'tienda-pinturas', 'Tiendas de pintura', 'Tiendas de pintura en Ibiza', 'tienda de pinturas ibiza', False),
    ('/servicios-pintura/', 'servicios-pintura', 'Servicios', 'Servicios de pintura en Ibiza', 'servicios de pintura ibiza', False),
    ('/zonas/', 'zonas', 'Zonas', 'Pintores en toda la isla de Ibiza: zonas de trabajo', 'pintores ibiza zonas', False),
    ('/aviso-legal/', 'aviso-legal', 'Aviso legal', 'Aviso legal', '', True),
    ('/politica-de-privacidad/', 'politica-de-privacidad', 'Política de privacidad', 'Política de privacidad', '', True),
    ('/politica-de-cookies/', 'politica-de-cookies', 'Política de cookies', 'Política de cookies', '', True),
    ('/condiciones/', 'condiciones', 'Condiciones del servicio', 'Condiciones del servicio', '', True),
]


def escribir(ruta, datos):
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def esqueleto(url, slug, titulo, h1, clave, noindex=False):
    return {
        'titulo': titulo,
        'url': url,
        'slug': slug,
        'h1': h1,
        'entradilla': '',
        'cta': None if noindex else {'url': '/presupuesto/', 'texto': 'Pedir presupuesto gratis'},
        'hero': None,
        'metaTitulo': h1 if len(h1) <= 60 else titulo + ' - Pintor Ibiza',
        'metaDescripcion': PENDIENTE,
        'focusKeyword': clave,
        'imagenPrincipal': None,
        'faq': [],
        'estado': 'ESQUELETO',
        **({'noindex': True} if noindex else {}),
        'html': ('<section class="seccion"><div class="contenedor"><div class="prosa">'
                 '<p>PENDIENTE: texto en preparación.</p></div></div></section>'
                 + ('<!--formulario-->' if url == '/' else '')),
    }


def main():
    PAGINAS.mkdir(parents=True, exist_ok=True)
    paginas = []  # (url, slug, titulo, h1, clave, noindex)

    for g in GENERALES:
        paginas.append(g)

    menu_columnas, fuera_menu, todos_servicios = [], [], []
    for titulo, en_menu, lista in SERVICIOS:
        enlaces = [{'texto': t, 'url': u} for u, t, _, _ in lista]
        (menu_columnas if en_menu else fuera_menu).append({'titulo': titulo, 'enlaces': enlaces})
        todos_servicios += enlaces
        for u, t, h1, clave in lista:
            paginas.append((u, u.strip('/'), t, h1, clave, False))

    # Zonas
    zonas, grupos, locales_familia = {}, [], []
    nav_zonas, nav_familia = [], {f: [] for f in PREFIJO}
    for clave, nombre, oficial, locs in MUNICIPIOS:
        zonas[clave] = {'nombre': nombre, 'oficial': oficial, 'tipo': 'municipio',
                        'municipio': clave, 'familias': FAMILIAS_MUNICIPIO}
        grupo = [clave]
        hijos_loc = []
        for lclave, lnombre, loficial in locs:
            grande = lclave in LOCALIDADES_CON_PLADUR_ESCAYOLA
            zonas[lclave] = {'nombre': lnombre, 'oficial': loficial, 'tipo': 'localidad', 'municipio': clave,
                             'familias': FAMILIAS_LOCALIDAD_GRANDE if grande else ['pintores']}
            grupo.append(lclave)
            hijos_loc.append({'texto': lnombre, 'url': f'/{lclave}/'})
            paginas.append((f'/{lclave}/', lclave, f'Pintor {lnombre}', f'Pintor en {lnombre}, Ibiza',
                            f'pintor {lnombre.lower()}', False))
            if grande:
                locales_familia.append((lclave, lnombre))
        grupos.append({'nombre': nombre, 'oficial': oficial, 'zonas': grupo})
        nav_zonas.append({'texto': nombre, 'url': f'/{clave}/', 'hijos': hijos_loc})
        h1_mun = f'Pintor en {nombre}' + (f' ({oficial})' if oficial != nombre else '')
        paginas.append((f'/{clave}/', clave, f'Pintor {nombre}', h1_mun, f'pintor {nombre.lower()}', False))
        for fam, pref in PREFIJO.items():
            menu_txt, h1_tpl, kw_tpl = TEXTO_FAMILIA[fam]
            u = f'/{pref}{clave}/'
            nav_familia[fam].append({'texto': menu_txt.format(n=nombre), 'url': u})
            paginas.append((u, f'{pref}{clave}', menu_txt.format(n=nombre), h1_tpl.format(n=nombre),
                            kw_tpl.format(k=nombre.lower()), False))

    # Pladur y escayola de las localidades grandes, detrás de las de los municipios.
    for lclave, lnombre in locales_familia:
        for fam in ('escayola', 'pladur'):
            pref = PREFIJO[fam]
            menu_txt, h1_tpl, kw_tpl = TEXTO_FAMILIA[fam]
            u = f'/{pref}{lclave}/'
            nav_familia[fam].append({'texto': menu_txt.format(n=lnombre), 'url': u})
            paginas.append((u, f'{pref}{lclave}', menu_txt.format(n=lnombre), h1_tpl.format(n=lnombre) + ', Ibiza',
                            kw_tpl.format(k=lnombre.lower()), False))

    escribir(DATOS / 'zonas.json', {
        '_comentario': ('Generado por scripts/estructura.py: no editar a mano. Cada municipio es un grupo '
                        '(el municipio primero y luego sus localidades). Los municipios tienen las 4 familias '
                        '(pintores, fachadas, escayola, pladur); las localidades, la de pintores y, las grandes, también escayola y pladur. '
                        'Fuentes de población en analisis/fuentes-zonas.md.'),
        'grupos': grupos,
        'zonas': zonas,
    })

    # site.json: navegación completa (schema, migas, llms.txt)
    sitio_previo = {}
    if (DATOS / 'site.json').exists():
        sitio_previo = json.loads((DATOS / 'site.json').read_text(encoding='utf-8'))
    conservar = lambda k, v: sitio_previo.get(k, v)
    escribir(DATOS / 'site.json', {
        'nombre': 'Pintor Ibiza',
        'dominio': DOMINIO,
        'idioma': 'es',
        'email': conservar('email', 'PENDIENTE-EMAIL-DE-CONTACTO'),
        'contacto': conservar('contacto', {'telefono': PENDIENTE, 'whatsapp': PENDIENTE}),
        'direccion': conservar('direccion', {'localidad': PENDIENTE, 'calle': PENDIENTE, 'cp': PENDIENTE}),
        'idiomas': conservar('idiomas', ['es']),
        'logo': conservar('logo', '/img/pintor-ibiza.webp'),
        'logoAlt': 'Pintor Ibiza',
        '_comentario_baseImagenes': 'Dejar SIEMPRE en cadena vacia para produccion.',
        'baseImagenes': '',
        'analytics': conservar('analytics', {'_nota': 'ID de Google Analytics (G-XXXXXXX). Vacío = no se inserta.', 'google': ''}),
        'verificaciones': conservar('verificaciones', {'google': PENDIENTE, 'bing': PENDIENTE}),
        'formulario': conservar('formulario', {
            'proveedor': 'Web3Forms',
            'endpoint': 'https://api.web3forms.com/submit',
            'accessKey': PENDIENTE,
            'asunto': 'Nueva consulta desde pintor-ibiza.com',
            'redireccion': f'{DOMINIO}/gracias/',
        }),
        'navegacion': [
            {'texto': 'Pintor Ibiza', 'url': '/'},
            {'texto': 'Empresa', 'url': '/empresa/'},
            {'texto': 'Precios', 'url': '/precio/', 'hijos': [
                {'texto': 'Cuánto cobra un pintor', 'url': '/cuanto-cobra-un-pintor/'},
                {'texto': 'Pintores baratos', 'url': '/baratos/'},
            ]},
            {'texto': 'Servicios', 'url': '/servicios-pintura/', 'hijos': todos_servicios},
            {'texto': 'Zonas', 'url': '/zonas/', 'hijos': nav_zonas},
            {'texto': 'Fachadas', 'url': '/pintores-de-fachadas/', 'hijos': nav_familia['fachadas']},
            {'texto': 'Escayola', 'url': '/escayolista/', 'hijos': nav_familia['escayola']},
            {'texto': 'Pladur', 'url': '/pladur/', 'hijos': nav_familia['pladur']},
            {'texto': 'Presupuesto', 'url': '/presupuesto/'},
            {'texto': 'Contacto', 'url': '/contacto/'},
        ],
        'pie': {'copyright': 'Pintor Ibiza', 'enlaces': [
            {'texto': 'Aviso legal', 'url': '/aviso-legal/'},
            {'texto': 'Política de privacidad', 'url': '/politica-de-privacidad/'},
            {'texto': 'Política de cookies', 'url': '/politica-de-cookies/'},
            {'texto': 'Condiciones', 'url': '/condiciones/'},
        ]},
    })

    escribir(DATOS / 'menu.json', {
        '_comentario': ('Generado por scripts/estructura.py. Menú visible y pie. site.navegacion sigue '
                        'siendo la fuente completa para schema, migas y llms.txt.'),
        'principal': [
            {'texto': 'Servicios', 'url': '/servicios-pintura/', 'columnas': menu_columnas,
             'todo': {'texto': 'Ver todos los servicios', 'url': '/servicios-pintura/'}},
            {'texto': 'Precios', 'url': '/precio/', 'hijos': [
                {'texto': 'Precios de pintura', 'url': '/precio/'},
                {'texto': 'Cuánto cobra un pintor', 'url': '/cuanto-cobra-un-pintor/'},
                {'texto': 'Pintores baratos', 'url': '/baratos/'},
            ]},
            {'texto': 'Zonas', 'url': '/zonas/',
             'hijos': [{'texto': z['texto'], 'url': z['url']} for z in nav_zonas],
             'todo': {'texto': 'Ver todas las zonas', 'url': '/zonas/'}},
            {'texto': 'Empresa', 'url': '/empresa/'},
            {'texto': 'Contacto', 'url': '/contacto/'},
        ],
        'serviciosFueraDelMenu': fuera_menu,
        'cta': {'texto': 'Presupuesto gratis', 'url': '/presupuesto/'},
        'pie': [
            {'titulo': 'Pintor Ibiza', 'enlaces': [
                {'texto': 'Pintor en Ibiza', 'url': '/'},
                {'texto': 'Empresa', 'url': '/empresa/'},
                {'texto': 'Presupuesto', 'url': '/presupuesto/'},
                {'texto': 'Contacto', 'url': '/contacto/'},
                {'texto': 'Tiendas de pintura', 'url': '/tienda-pinturas/'},
            ]},
            {'titulo': 'Servicios', 'enlaces': [
                {'texto': 'Pintar pisos', 'url': '/pintor-piso/'},
                {'texto': 'Fachadas', 'url': '/pintores-de-fachadas/'},
                {'texto': 'Villas y alquiler turístico', 'url': '/pintor-villas-alquiler-turistico/'},
                {'texto': 'Encalado de casas payesas', 'url': '/encalado-casas-payesas/'},
                {'texto': 'Todos los servicios', 'url': '/servicios-pintura/'},
            ]},
            {'titulo': 'Precios', 'enlaces': [
                {'texto': 'Precios de pintura', 'url': '/precio/'},
                {'texto': 'Cuánto cobra un pintor', 'url': '/cuanto-cobra-un-pintor/'},
                {'texto': 'Pintores baratos', 'url': '/baratos/'},
            ]},
            {'titulo': 'Zonas', 'enlaces': [
                *[{'texto': z['texto'], 'url': z['url']} for z in nav_zonas],
                {'texto': 'Todas las zonas', 'url': '/zonas/'},
            ]},
        ],
    })

    if not (DATOS / 'heroes.json').exists():
        escribir(DATOS / 'heroes.json', {
            '_nota': ('Foto de cabecera y alt de cada página. La rellena el paso de fotos '
                      '(analisis/fotos-valencia-a-ibiza.csv).'),
        })

    urls = [p[0] for p in paginas]
    assert len(urls) == len(set(urls)), 'URL repetida en la estructura'
    nuevas = 0
    for url, slug, titulo, h1, clave, noindex in paginas:
        ruta = PAGINAS / f'{slug}.json'
        if not ruta.exists():
            escribir(ruta, esqueleto(url, slug, titulo, h1, clave, noindex))
            nuevas += 1
    print(f'{len(paginas)} páginas en la estructura; {nuevas} esqueletos nuevos; '
          f'{len(zonas)} zonas; {len(todos_servicios)} servicios')


if __name__ == '__main__':
    main()
