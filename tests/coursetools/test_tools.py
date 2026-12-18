"""Pruebas de las herramientas de conversión del PDF (coursetools)."""

import re

import pymupdf
import pytest

from coursetools.extract_pages import is_decoration, merge
from coursetools.fix_pdf_unicode import BY_FONT, MATHPI, cmap, table_for


def test_cmap_lista_cada_codigo_con_su_texto():
    text = cmap({0x04: '=', 0x02: '−', 0x10: ''}).decode()
    assert '1 begincodespacerange' in text
    assert '<04> <003D>' in text
    assert '<02> <2212>' in text
    # Un glifo que no aporta texto (una barra de fracción) se mapea a un espacio de ancho cero.
    assert '<10> <200B>' in text
    assert re.search(r'^3 beginbfchar$', text, re.M)


def test_cmap_parte_en_bloques_de_cien():
    text = cmap({code: 'x' for code in range(150)}).decode()
    assert re.findall(r'^(\d+) beginbfchar$', text, re.M) == ['100', '50']


@pytest.mark.parametrize(
    ('font', 'key', 'expected'),
    [
        ('MathematicalPi-One', 'H11005', '='),
        ('MathPiOneItalic', 'H9266', 'π'),
        ('MathematicalPi-Three', 'H20848', '∫'),
        ('Grk', '#112', 'π'),
        ('Grk', '#118', 'ω'),
        ('Optr', '#108', '∠'),
        ('Rads', '#65', '√'),
    ],
)
def test_tablas_de_glifos(font, key, expected):
    tabla = table_for(font)
    assert tabla is not None
    assert tabla[key] == expected


def test_fuentes_de_texto_no_se_tocan():
    assert table_for('Times-Roman') is None
    assert table_for('ItcKabel-Bold') is None


def test_tablas_sin_valores_vacios_inesperados():
    # Sólo los glifos que no aportan texto (barras, llaves horizontales) pueden mapearse a ''.
    vacios = {(f, k) for f, t in BY_FONT.items() for k, v in t.items() if v == ''}
    assert vacios == {('Optr', '#172'), ('Mtx', '#103'), ('Mtx', '#105')}
    assert all(MATHPI.values())


def test_merge_une_rectangulos_cercanos_y_separa_los_lejanos():
    rects = [pymupdf.Rect(0, 0, 10, 10), pymupdf.Rect(12, 0, 20, 10), pymupdf.Rect(100, 100, 110, 110)]
    merged = sorted(merge(rects, 4), key=lambda r: r.x0)
    assert merged == [pymupdf.Rect(0, 0, 20, 10), pymupdf.Rect(100, 100, 110, 110)]


AREA = pymupdf.Rect(0, 0, 615, 791)


def _drawing(rect, kinds, fill=None, color=(0, 0, 0)):
    return {'rect': pymupdf.Rect(rect), 'items': [(k,) for k in kinds], 'fill': fill, 'color': color}


@pytest.mark.parametrize(
    ('drawing', 'expected'),
    [
        (_drawing((-4, -27, 621, 792), ['l'] * 6), True),  # marcas de corte
        (_drawing((54, 74, 537, 74), ['l']), True),  # filete de columna
        (_drawing((221, 282, 537, 331), ['l', 'l']), True),  # filete de fin de problema con su marca
        (_drawing((54, 74, 207, 89), ['re'], fill=(0.9, 0.9, 0.9), color=None), True),  # fondo de "Ejemplo"
        (_drawing((66, 62, 72, 143), ['re'], fill=(0.5, 0.5, 0.5), color=None), True),  # barra vertical gris
        (_drawing((123, 186, 136, 200), ['c'] * 4, fill=(0.92, 0.92, 0.92), color=(0.3, 0.3, 0.3)), False),  # fuente
        (_drawing((100, 210, 102, 227), ['re'], fill=(1.0, 1.0, 1.0), color=None), False),  # hueco blanco de un cable
        (_drawing((76, 364, 196, 426), ['re', 'l']), False),  # cables de un circuito
    ],
)
def test_is_decoration(drawing, expected):
    assert is_decoration(drawing, AREA) is expected


def test_sections_de_capitulos_y_apendices():
    from coursetools.extract_pages import sections

    doc = pymupdf.open()
    for _ in range(7):
        doc.new_page()
    toc = [
        [1, 'Capítulo 1. Variables eléctricas ', 1],
        [1, 'Capítulo 2. Leyes básicas', 3],
        [1, 'Apéndice A. Ecuaciones simultáneas', 5],
        [1, 'Apéndice B. Números complejos', 6],
    ]
    doc.set_toc(toc)
    # Cada uno termina en la página anterior a la del siguiente (0-based); el último, en la última del PDF.
    assert sections(doc) == [
        ('cap01', 'Variables eléctricas', 0, 1),
        ('cap02', 'Leyes básicas', 2, 3),
        ('apA', 'Ecuaciones simultáneas', 4, 4),
        ('apB', 'Números complejos', 5, 6),
    ]
    doc.set_toc([[1, 'Prefacio', 1], [1, 'Índice', 7]])
    assert sections(doc) == []


def test_texto_de_la_pagina_en_orden_de_lectura():
    from coursetools.extract_pages import page_text, text_lines

    doc = pymupdf.open()
    pagina = doc.new_page(width=600, height=800)
    assert page_text(pagina) == ''
    assert text_lines(pagina) == []
    pagina.insert_text((60, 500), 'Abajo.', fontname='tiro', fontsize=9)
    pagina.insert_text((60, 100), 'Arriba.', fontname='tiro', fontsize=9)
    texto = page_text(pagina)
    assert texto.index('Arriba.') < texto.index('Abajo.')
    lineas = sorted(text_lines(pagina), key=lambda par: par[0].y0)
    assert [t for _, t in lineas] == ['Arriba.', 'Abajo.']
    assert lineas[0][0].y1 < 105 and lineas[1][0].y0 > 485


def test_figure_regions_con_su_rotulo_y_sin_el_texto():
    from coursetools.extract_pages import figure_regions

    doc = pymupdf.open()
    pagina = doc.new_page(width=600, height=800)
    pagina.draw_rect(pymupdf.Rect(100, 100, 200, 180))
    pagina.draw_line((120, 120), (180, 160))
    pagina.insert_text((205, 145), '5 V', fontname='tiro', fontsize=8)  # rótulo junto al dibujo
    pagina.insert_text((60, 400), 'Un párrafo del texto corrido, lejos de la figura y bastante largo.', fontsize=9)
    [region] = figure_regions(pagina)
    rotulo = pagina.search_for('5 V')[0]
    assert region.contains(pymupdf.Rect(100, 100, 200, 180))
    assert region.contains(rotulo)
    assert region.y1 < 390


def _fuente_con_codificacion(doc, codificacion):
    """Una fuente Type 1 (sin página) cuya /Encoding es `codificacion`: un nombre o un diccionario aparte."""
    if codificacion.startswith('<<'):
        xref = doc.get_new_xref()
        doc.update_object(xref, codificacion)
        codificacion = f'{xref} 0 R'
    fuente = doc.get_new_xref()
    doc.update_object(
        fuente, f'<< /Type /Font /Subtype /Type1 /BaseFont /MathematicalPi-One /Encoding {codificacion} >>'
    )
    return fuente


def test_differences_y_codificacion_base():
    from coursetools.fix_pdf_unicode import base_decoder, differences

    doc = pymupdf.open()
    mac = _fuente_con_codificacion(
        doc, '<< /Type /Encoding /BaseEncoding /MacRomanEncoding /Differences [32 /H11005 /H11001 40 /H9266] >>'
    )
    assert differences(doc, mac) == {32: 'H11005', 33: 'H11001', 40: 'H9266'}
    assert base_decoder(doc, mac)(0x8A) == 'ä'  # en MacRoman; en cp1252 sería «Š»
    win = _fuente_con_codificacion(doc, '/WinAnsiEncoding')
    assert differences(doc, win) == {}
    decode = base_decoder(doc, win)
    assert decode(0x8A) == 'Š'
    assert decode(0x81) == '\x81'  # sin carácter en cp1252: queda el código
    sin_tabla = _fuente_con_codificacion(doc, '<< /Type /Encoding /BaseEncoding /WinAnsiEncoding >>')
    assert differences(doc, sin_tabla) == {}


def test_formatear_respuestas():
    from coursetools.generar_respuestas import formatear, respuesta

    assert formatear(2.0 / 3.0) == '0.6667'
    assert formatear(1.5e-6) == r'$1.5\times 10^{-6}$'
    assert formatear(0.0) == '0'
    assert formatear(-0.25) == '−0.25'
    assert formatear(-3) == '−3'
    assert formatear(3 - 4j) == '5∠−53.13°'
    assert formatear(3 + 4j) == '5∠53.13°'
    assert formatear(2 + 0j) == '2'
    assert formatear([1.0, 2.5]) == '1, 2.5'
    assert respuesta({'i_o [A]': 0.25, 'metodo': 'LCK', 'v': 'abierta'}) == 'i_o = 0.25 A; v = abierta'
    assert respuesta({'theta [°]': 20.0}) == 'theta = 20°'


def test_pagina_de_respuestas(tmp_path, monkeypatch):
    import types

    from coursetools import generar_respuestas
    from coursetools.generar_respuestas import pagina

    monkeypatch.setattr(generar_respuestas, 'ROOT', tmp_path)  # sin archivos sueltos ni figuras
    modulo = types.SimpleNamespace(
        TITULO='Leyes básicas',
        SECCIONES={'2.2': range(1, 2), '2.3 y 2.4': range(2, 3), 'Mayor extensión': range(3, 4)},
        problema_2_1=lambda: {'R [Ω]': 10.0, 'metodo': 'Ley de Ohm'},
        problema_2_2=lambda: {'P [W]': 2.0, 'metodo': 'P = VI', 'nota': 'una de varias'},
        problema_2_3=lambda: {'R_1 [Ω]': 1e3, 'metodo': 'Diseño'},
    )
    texto = pagina(modulo, 'cap02')
    assert texto.startswith('# Respuestas del capítulo 2: Leyes básicas')
    # Un bloque por problema, con el ancla del número en el div, para enlazarlo: #p2-1.
    bloque = '<div class="problema" id="p2-1" markdown>\n\n**2.1** — R = 10 Ω\n\nLey de Ohm\n\n</div>\n'
    assert bloque in texto
    assert '**2.2** — P = 2 W\n\nP = VI *Nota: una de varias*\n' in texto
    assert '## Sección 2.2' in texto
    assert '## Secciones 2.3 y 2.4' in texto
    assert '## Mayor extensión' in texto
    assert '<div class="problema" id="p2-3" markdown>\n\n**2.3** — R_1 = 1000 Ω\n' in texto
    assert 'Las magnitudes van en unidades del SI.' in texto
    assert 'fasores' not in texto
    # Sin archivos sueltos no hay caja de código ni la frase que la presenta.
    assert '???' not in texto and 'Código del problema' not in texto
    assert '|' not in texto  # ni una tabla
    modulo.problema_2_1 = lambda: {'R [Ω]': 10.0, 'metodo': '$\frac{V}{I}$'}
    with pytest.raises(ValueError, match='carácter de control'):
        pagina(modulo, 'cap02')


def _modulo_de_dos_problemas():
    import types

    return types.SimpleNamespace(
        TITULO='Leyes básicas',
        SECCIONES={'2.2': range(1, 3)},
        problema_2_1=lambda: {'R [Ω]': 10.0, 'metodo': 'Ley de Ohm'},
        problema_2_2=lambda: {'i [A]': 2.0, 'metodo': 'LCK'},
    )


def test_pagina_de_respuestas_con_figuras():
    from coursetools.generar_respuestas import pagina

    modulo = _modulo_de_dos_problemas()
    sin_figuras = pagina(modulo, 'cap02')
    # Sin figuras (o con un mapa vacío) la página no cambia.
    assert pagina(modulo, 'cap02', {}) == sin_figuras
    texto = pagina(modulo, 'cap02', {'2.1': ['2.68', '2.70']})
    atributos = 'align=right width="160" loading="lazy"'
    miniatura = '[![Figura {0} del libro](img/cap02/fig-{1}.png){{ ' + atributos + ' }}](img/cap02/fig-{1}.png)'
    figuras = f'{miniatura.format("2.68", "2-68")} {miniatura.format("2.70", "2-70")}'
    # Las miniaturas van primero en el bloque, para que floten a la derecha del número y la respuesta.
    assert f'<div class="problema" id="p2-1" markdown>\n\n{figuras}\n\n**2.1** — R = 10 Ω\n' in texto
    assert '<div class="problema" id="p2-2" markdown>\n\n**2.2** — i = 2 A\n' in texto
    assert texto.replace(f'{figuras}\n\n', '') == sin_figuras


def test_pagina_de_respuestas_con_caja_de_codigo(tmp_path, monkeypatch):
    from coursetools import generar_respuestas

    monkeypatch.setattr(generar_respuestas, 'ROOT', tmp_path)
    carpeta = tmp_path / 'src' / 'course' / 'respuestas' / 'cap02' / 'problemas'
    carpeta.mkdir(parents=True)
    for extension in ('cir', 'py', 'm'):
        (carpeta / f'problema_2_1.{extension}').write_text('', encoding='utf-8')
    (carpeta / 'problema_2_2.py').write_text('', encoding='utf-8')  # sin circuito: sólo Python y Octave
    (carpeta / 'problema_2_2.m').write_text('', encoding='utf-8')
    texto = generar_respuestas.pagina(_modulo_de_dos_problemas(), 'cap02')
    ruta = 'src/course/respuestas/cap02/problemas'
    caja = (
        '??? example "Código del problema 2.1"\n\n'
        '    === "SPICE (Interactivo)"\n\n'
        f'        ```spice\n        --8<-- "{ruta}/problema_2_1.cir"\n        ```\n\n'
        '    === "Python"\n\n'
        f'        ```python title="problema_2_1.py"\n        --8<-- "{ruta}/problema_2_1.py"\n        ```\n\n'
        '    === "Octave"\n\n'
        f'        ```matlab title="problema_2_1.m"\n        --8<-- "{ruta}/problema_2_1.m"\n        ```\n\n'
        '</div>\n'
    )
    assert f'Ley de Ohm\n\n{caja}' in texto
    bloque_2_2 = texto[texto.index('id="p2-2"') :]
    assert 'SPICE' not in bloque_2_2 and '=== "Python"' in bloque_2_2 and '=== "Octave"' in bloque_2_2
    assert 'La caja «Código del problema»' in texto


def test_figuras_del_capitulo(tmp_path, monkeypatch):
    from coursetools import generar_respuestas

    monkeypatch.setattr(generar_respuestas, 'ROOT', tmp_path)
    assert generar_respuestas.figuras_del_capitulo('cap02') == {}
    src = tmp_path / 'src' / 'course' / 'respuestas' / 'cap02'
    src.mkdir(parents=True)
    (src / 'figuras.json').write_text('{"2.4": ["2.68"]}', encoding='utf-8')
    with pytest.raises(FileNotFoundError, match='figura 2.68'):
        generar_respuestas.figuras_del_capitulo('cap02')
    img = tmp_path / 'docs' / 'respuestas' / 'img' / 'cap02'
    img.mkdir(parents=True)
    (img / 'fig-2-68.png').write_bytes(b'')
    assert generar_respuestas.figuras_del_capitulo('cap02') == {'2.4': ['2.68']}


def test_generador_escribe_lf(tmp_path, monkeypatch):
    from coursetools import generar_respuestas

    modulo = _modulo_de_dos_problemas()
    modulo.ARCHIVO = 'cap02-leyes-basicas'
    monkeypatch.setattr(generar_respuestas, 'ROOT', tmp_path)
    monkeypatch.setattr(generar_respuestas, 'cargar', lambda clave: modulo)
    (tmp_path / 'docs' / 'respuestas').mkdir(parents=True)
    generar_respuestas.main('cap02')
    datos = (tmp_path / 'docs' / 'respuestas' / 'cap02-leyes-basicas.md').read_bytes()
    assert b'\r' not in datos
    assert datos.decode('utf-8') == generar_respuestas.pagina(modulo, 'cap02')


def test_citas_de_figuras_y_pies():
    from coursetools.recortar_figuras_problemas import (
        citas,
        clave_numerica,
        diferencias,
        figuras_por_problema,
        problemas_del_pie,
    )

    assert citas('Calcule i en la figura 2.68 cuando el interruptor está en 1.') == ['2.68']
    assert citas('En las figuras 2.70 y 2.71, y en la Figura 2.5, 2.6 e 2.7.') == ['2.70', '2.71', '2.5', '2.6', '2.7']
    assert citas('Repita el problema 2.12.') == []
    assert problemas_del_pie('Para el problema 2.4.') == ['2.4']
    assert problemas_del_pie('Para los problemas 2.30 y 2.31.') == ['2.30', '2.31']
    assert problemas_del_pie('Para la pregunta de repaso 2.9.') == []
    assert sorted(['2.10', '2.9', '2.100'], key=clave_numerica) == ['2.9', '2.10', '2.100']
    textos = {'2.4': 'Halle i en la figura 2.68.', '2.5': 'Repita el problema 2.4 con 6 V.', '2.6': 'Halle v.'}
    nombrados = {'2.68': ['2.4', '2.5']}
    assert figuras_por_problema(textos, nombrados) == {'2.4': ['2.68'], '2.5': ['2.68']}
    assert diferencias(textos, nombrados) == ['2.5: el pie de la figura 2.68 lo nombra, pero el enunciado no la cita']


def test_problema_que_repite_hereda_la_figura():
    from coursetools.recortar_figuras_problemas import heredar, problema_que_repite

    assert problema_que_repite('3.35', '3.35 Repita el problema 3.5 aplicando el análisis de lazos.') == '3.5'
    assert problema_que_repite('4.76', '*4.76 Resuelva el problema 4.34 usando PSpice.') == '4.34'
    assert problema_que_repite('5.69', '5.69 Repita el problema anterior si Rf = 10 kΩ.') == '5.68'
    assert problema_que_repite('5.75', '5.75 Repita el ejemplo 5.11 usando PSpice.') is None
    assert problema_que_repite('8.29', '8.29 Resuelva las siguientes ecuaciones diferenciales.') is None
    textos = {
        '3.5': '3.5 Halle vo en la figura 3.54.',
        '3.35': '3.35 Repita el problema 3.5 aplicando el análisis de lazos.',
        '3.36': '3.36 Repita el problema 3.35 usando PSpice.',
        '3.37': '3.37 Resuelva el problema 3.5 con otra fuente.',
        '3.38': '3.38 Repita el problema 3.6.',
    }
    figuras = {'3.5': ['3.54'], '3.37': ['3.57']}
    # 3.35 hereda; 3.36 hereda en cadena; 3.37 ya tiene su figura; 3.38 repite uno sin figura; las fijas a mano no.
    assert heredar(dict(textos), dict(figuras)) == {
        '3.5': ['3.54'],
        '3.35': ['3.54'],
        '3.36': ['3.54'],
        '3.37': ['3.57'],
    }
    # Con 3.35 fijado sin figura, ni 3.35 ni 3.36 (que lo repite) heredan; 3.37, sin la suya, hereda la de 3.5.
    fijado = heredar(dict(textos), {'3.5': ['3.54'], '3.35': []}, fijas={'3.35': []})
    assert fijado == {'3.5': ['3.54'], '3.35': [], '3.37': ['3.54']}


def test_renglon_con_asterisco_y_ligadura():
    from coursetools.recortar_figuras_problemas import Renglon, citas

    def span(texto, fuente, x):
        return {'text': texto, 'font': fuente, 'size': 9.0, 'origin': (x, 109.0)}

    linea = {
        'bbox': (60, 100, 250, 111),
        'spans': [
            span('*', 'Times-Roman', 60),
            span('3.27', 'Times-Bold', 64),
            span(' Halle la ﬁgura 3.76.', 'Times-Roman', 80),
        ],
    }
    renglon = Renglon(1, linea, 300)
    assert renglon.numero_de_problema(3) == '3.27'
    assert citas(renglon.texto) == ['3.76']
    # El libro compuso «*5.18» en redonda: con asterisco no hace falta la negrita; sin él, sí.
    redonda = {'bbox': (60, 100, 250, 111), 'spans': [span('*5.18 En referencia al circuito', 'Times-Roman', 60)]}
    assert Renglon(1, redonda, 300).numero_de_problema(5) == '5.18'
    redonda['spans'] = [span('5.18 en referencia al circuito', 'Times-Roman', 60)]
    assert Renglon(1, redonda, 300).numero_de_problema(5) is None


def _pagina_de_problemas(doc, partida=False):
    """Una página a dos columnas (mitad en x = 300) con el encabezado «Problemas» y el problema 2.1.

    Con `partida`, la figura 2.5 empieza al pie de la columna izquierda y termina arriba de la derecha, con su pie.
    """
    pagina = doc.new_page(width=600, height=800)
    pagina.insert_text((60, 90), 'Problemas', fontname='tiro', fontsize=14)
    pagina.insert_text((60, 120), '2.1', fontname='tibo', fontsize=9)
    pagina.insert_text((80, 120), 'Halle i en el circuito de la figura 2.5. Suponga', fontname='tiro', fontsize=9)
    pagina.insert_text((80, 130), 'R.', fontname='tiro', fontsize=9)  # renglón corto: sigue siendo enunciado
    if partida:
        pagina.draw_rect(pymupdf.Rect(80, 600, 200, 700))
        pagina.draw_rect(pymupdf.Rect(380, 80, 500, 150))
        pagina.insert_text((330, 175), 'Figura 2.5', fontname='tibo', fontsize=9)
        return pagina
    pagina.draw_rect(pymupdf.Rect(80, 160, 200, 230))
    pagina.draw_line((80, 250), (200, 250))  # un cable recto: rectángulo de alto nulo
    pagina.insert_text((210, 200), '5 V', fontname='tiro', fontsize=8)  # rótulo
    # La figura invade la columna derecha: esta pieza tiene el centro en x = 312 y toca el cable.
    pagina.draw_rect(pymupdf.Rect(205, 236, 420, 244))
    # Un ícono de PSpice: rellenos chicos sin trazo, separados del dibujo.
    for x in (250, 264, 278):
        pagina.draw_rect(pymupdf.Rect(x, 136, x + 12, 148), color=None, fill=(0.1, 0.1, 0.1))
    pagina.insert_text((60, 280), 'Figura 2.5', fontname='tibo', fontsize=9)
    pagina.insert_text((60, 292), 'Para el problema 2.1.', fontname='tiro', fontsize=9)
    pagina.insert_text((60, 320), '2.2', fontname='tibo', fontsize=9)
    pagina.insert_text((80, 320), 'Halle la resistencia de una bombilla de 60 W.', fontname='tiro', fontsize=9)
    return pagina


def test_enunciados_y_recorte(monkeypatch):
    from coursetools import recortar_figuras_problemas as recortar

    monkeypatch.setattr(recortar, 'paginas_del_capitulo', lambda clave: [1, 1])
    doc = pymupdf.open()
    _pagina_de_problemas(doc)
    textos, pies, nombrados = recortar.enunciados(doc, 'cap02', 2)
    assert set(textos) == {'2.1', '2.2'}
    assert 'figura 2.5' in textos['2.1']
    assert textos['2.1'].endswith('R.')
    assert nombrados == {'2.5': ['2.1']}
    assert recortar.figuras_por_problema(textos, nombrados) == {'2.1': ['2.5']}
    numero, pie = pies['2.5']
    [(pagina, rect)] = recortar.recortes(doc, numero, pie)
    assert pagina == 1
    # El dibujo, el cable, el rótulo «5 V» y la parte en la otra columna entran; el enunciado («R.», y = 130),
    # el ícono (y = 136 a 148) y el pie (y ≈ 271) no.
    assert rect.x0 < 80 and rect.x1 > 420 and rect.y0 < 160 and rect.y1 > 250
    assert rect.y0 > 148 and rect.y1 < pie.y0
    assert recortar.imagen(doc, [(pagina, rect)]).width == doc[0].get_pixmap(dpi=recortar.DPI, clip=rect).width
    # Un recorte que abarca el ícono, aunque sea en parte (un rectángulo a mano, o una figura que lo rodea), lo
    # pinta de blanco: acá el borde de arriba corta el ícono por la mitad.
    zona = pymupdf.Rect(240, 141, 290, 158)
    [icono] = recortar.iconos(doc[0], zona)
    assert icono.contains(pymupdf.Rect(251, 137, 275, 147))
    escala = recortar.DPI / 72
    centro = (round((256 - zona.x0) * escala), round((142 - zona.y0) * escala))
    assert doc[0].get_pixmap(dpi=recortar.DPI, clip=zona).pixel(*centro) != (255, 255, 255)
    assert recortar.imagen(doc, [(1, zona)]).pixel(*centro) == (255, 255, 255)
    # Una punta de flecha sola (un relleno chico, sin el eje, que es un filete) no es un ícono.
    flecha = doc.new_page(width=600, height=800)
    flecha.draw_polyline([(100, 100), (106, 103), (100, 106)], color=None, fill=(0.2, 0.2, 0.2), closePath=True)
    assert recortar.iconos(flecha, pymupdf.Rect(90, 90, 120, 120)) == []
    # Un borne con su tierra, hechos de rellenos chicos, tampoco: el rótulo «−» de al lado los ata a la figura.
    for y in (200, 206, 212):
        flecha.draw_rect(pymupdf.Rect(100, y, 106, y + 4), color=None, fill=(0.1, 0.1, 0.1))
    zona = pymupdf.Rect(90, 185, 130, 220)
    assert len(recortar.iconos(flecha, zona)) == 1
    flecha.insert_text((109, 204), '−', fontname='tiro', fontsize=8)
    assert recortar.iconos(flecha, zona) == []


def test_recorte_de_figura_partida(monkeypatch):
    from coursetools import recortar_figuras_problemas as recortar

    monkeypatch.setattr(recortar, 'paginas_del_capitulo', lambda clave: [1, 1])
    doc = pymupdf.open()
    _pagina_de_problemas(doc, partida=True)
    _, pies, _ = recortar.enunciados(doc, 'cap02', 2)
    partes = recortar.recortes(doc, *pies['2.5'])
    assert [numero for numero, _ in partes] == [1, 1]
    (_, abajo_izquierda), (_, arriba_derecha) = partes
    assert abajo_izquierda.contains(pymupdf.Rect(80, 600, 200, 700))
    assert arriba_derecha.contains(pymupdf.Rect(380, 80, 500, 150))
    hoja = recortar.imagen(doc, partes)
    pixmaps = [doc[0].get_pixmap(dpi=recortar.DPI, clip=r) for _, r in partes]
    assert hoja.width == max(p.width for p in pixmaps)
    assert hoja.height == sum(p.height for p in pixmaps) + recortar.DPI // 10


def test_caja_de_un_dibujo_con_todos_sus_puntos():
    """El rectángulo de un dibujo abarca todos los puntos de su trazado, aunque PyMuPDF dé uno más chico."""
    from coursetools import recortar_figuras_problemas as recortar

    dibujo = {
        'rect': pymupdf.Rect(309, 336, 528, 336),  # como lo da PyMuPDF en la figura 17.57: sólo el eje horizontal
        'items': [
            ('l', pymupdf.Point(309, 336), pymupdf.Point(528, 336)),
            ('l', pymupdf.Point(398, 298), pymupdf.Point(398, 336)),
        ],
    }
    assert recortar.caja(dibujo) == pymupdf.Rect(309, 298, 528, 336)


def test_pie_en_ingles():
    """El libro dejó en inglés el pie de la figura 17.58 («Figure 17.58»): también es un pie."""
    from coursetools import recortar_figuras_problemas as recortar

    doc = pymupdf.open()
    pagina = doc.new_page(width=600, height=800)
    pagina.insert_text((60, 100), 'Figure 17.58', fontname='tibo', fontsize=9)
    pagina.insert_text((60, 120), 'Figures 17.58', fontname='tibo', fontsize=9)
    assert [r.pie() for r in recortar.renglones(pagina)] == ['17.58', None]


def test_recorte_sin_decoraciones_que_entran():
    """La barra gris de «Problema de práctica» que entra en el recorte se pinta; un cable que asoma, no."""
    from coursetools import recortar_figuras_problemas as recortar

    doc = pymupdf.open()
    pagina = doc.new_page(width=600, height=800)
    gris = (0.5, 0.5, 0.5)
    pagina.draw_rect(pymupdf.Rect(546, 574, 552, 634), color=None, fill=gris)  # la barra, de 60 pt de alto
    pagina.draw_rect(pymupdf.Rect(450, 690, 451, 698), color=None, fill=gris)  # un cable fino que asoma 3 pt
    rect = pymupdf.Rect(420, 627, 561, 695)
    assert recortar.decoraciones(pagina, rect) == [pymupdf.Rect(546, 574, 552, 634)]
    pixmap = recortar.recortar(pagina, rect)
    escala = recortar.DPI / 72
    assert pixmap.pixel(int((549 - 420) * escala), int((630 - 627) * escala)) == (255, 255, 255)
    assert pixmap.pixel(int((450.5 - 420) * escala), int((693 - 627) * escala)) != (255, 255, 255)


def test_recorte_debajo_de_una_figura_ancha():
    """Arriba de la columna derecha termina una figura ancha con pie a la izquierda: no entra en la de abajo."""
    from coursetools import recortar_figuras_problemas as recortar

    doc = pymupdf.open()
    pagina = doc.new_page(width=600, height=800)
    pagina.draw_rect(pymupdf.Rect(80, 100, 300, 200))  # figura ancha: parte izquierda
    pagina.draw_rect(pymupdf.Rect(302, 100, 450, 200))  # y parte derecha, pegada
    pagina.insert_text((60, 215), 'Figura 2.5', fontname='tibo', fontsize=9)
    pagina.insert_text((60, 227), 'Para el problema 2.1.', fontname='tiro', fontsize=9)
    pagina.draw_rect(pymupdf.Rect(380, 240, 500, 300))  # la figura de la columna derecha
    pagina.insert_text((330, 320), 'Figura 2.6', fontname='tibo', fontsize=9)
    [pie] = [r.rect for r in recortar.renglones(pagina) if r.pie() == '2.6']
    [(_, rect)] = recortar.recortes(doc, 1, pie)
    assert rect.y0 > 200 and rect.contains(pymupdf.Rect(380, 240, 500, 300))


def test_recorte_con_un_eje_que_pasa_la_mitad():
    """La punta de un eje que pasa apenas a la otra columna (figura 18.35) no hace ajena a la figura."""
    from coursetools import recortar_figuras_problemas as recortar

    doc = pymupdf.open()
    pagina = doc.new_page(width=600, height=800)
    pagina.insert_text((60, 190), 'Texto de la columna izquierda.', fontname='tiro', fontsize=9)
    pagina.insert_text((330, 100), 'Texto de la columna derecha.', fontname='tiro', fontsize=9)
    pagina.draw_line(pymupdf.Point(299, 200), pymupdf.Point(299, 150))  # eje, centrado a la izquierda de la mitad
    pagina.draw_polyline([(297, 150), (301, 150), (299, 146), (297, 150)], color=None, fill=(0, 0, 0))
    pagina.draw_rect(pymupdf.Rect(305, 160, 400, 200))
    pagina.insert_text((330, 220), 'Figura 2.6', fontname='tibo', fontsize=9)
    [pie] = [r.rect for r in recortar.renglones(pagina) if r.pie() == '2.6']
    [(_, rect)] = recortar.recortes(doc, 1, pie)
    assert rect.contains(pymupdf.Rect(305, 160, 400, 200))


def test_recortador_con_pie_errado(monkeypatch, tmp_path):
    """El ajuste "pies" corrige el número de un pie mal impreso; el recorte y figuras.json usan el bueno."""
    import json

    from coursetools import recortar_figuras_problemas as recortar

    doc = pymupdf.open()
    _pagina_de_problemas(doc)
    doc.save(tmp_path / 'libro.pdf')
    monkeypatch.setattr(recortar, 'PDF', tmp_path / 'libro.pdf')
    monkeypatch.setattr(recortar, 'ROOT', tmp_path)
    monkeypatch.setattr(recortar, 'paginas_del_capitulo', lambda clave: [1, 1])
    src = tmp_path / 'src' / 'course' / 'respuestas' / 'cap02'
    src.mkdir(parents=True)
    # Supongamos que el pie «Figura 2.5» es en realidad el de la figura 2.50, la que cita el enunciado.
    ajustes = {'pies': {'2.5': '2.50'}, 'problemas': {'2.1': ['2.50']}}
    (src / 'figuras_ajustes.json').write_text(json.dumps(ajustes), encoding='utf-8')
    recortar.main('cap02')
    assert json.loads((src / 'figuras.json').read_text(encoding='utf-8')) == {'2.1': ['2.50']}
    assert [r.name for r in (tmp_path / 'docs' / 'respuestas' / 'img' / 'cap02').iterdir()] == ['fig-2-50.png']


def _png(ancho, alto):
    """Lo mínimo de un PNG para leer su tamaño: la firma y el encabezado IHDR."""
    import struct

    return b'\x89PNG\r\n\x1a\n' + struct.pack('>I', 13) + b'IHDR' + struct.pack('>II', ancho, alto) + bytes(9)


_MAZO = """## Resumen

- Algo.

## Para practicar

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 2.2 Ley de Ohm | 2.1, 2.2 | 2.1 a 2.4 |
| Problemas de mayor extensión | 2.5 | 2.5 y 2.6 |

::: {.notes}
Notas de la tabla.
:::
"""

_APUNTES = """## Para practicar

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 2.2 Ley de Ohm | 2.1, 2.2 | 2.1 a 2.4 |
| Problemas de mayor extensión | 2.5 | 2.5 y 2.6 |

Texto que sigue a la tabla: 2.1.
"""


def _capitulo_de_prueba(tmp_path):
    """Un capítulo 2 mínimo: mazo, apuntes, respuestas, figuras.json, practicar.json e imágenes."""
    import json

    (tmp_path / 'slides').mkdir()
    (tmp_path / 'slides' / 'cap02-leyes.qmd').write_text(_MAZO, encoding='utf-8', newline='\n')
    (tmp_path / 'docs' / 'apuntes').mkdir(parents=True)
    (tmp_path / 'docs' / 'apuntes' / 'cap02-leyes.md').write_text(_APUNTES, encoding='utf-8', newline='\n')
    respuestas = '\n'.join(f'| <span id="p2-{n}"></span>2.{n} | x | y |' for n in (1, 2, 5))
    (tmp_path / 'src' / 'course' / 'respuestas' / 'cap02').mkdir(parents=True)
    (tmp_path / 'docs' / 'respuestas').mkdir()
    (tmp_path / 'docs' / 'respuestas' / 'cap02-leyes.md').write_text(respuestas, encoding='utf-8')
    src = tmp_path / 'src' / 'course' / 'respuestas' / 'cap02'
    (src / 'figuras.json').write_text(json.dumps({'2.1': ['2.60'], '2.2': ['2.61', '2.62']}), encoding='utf-8')
    tema = 'una frase propia de ocho palabras sobre el problema'
    datos = {'2.1': {'pagina': 67, 'tema': tema}, '2.2': {'pagina': 67, 'tema': tema}}
    datos['2.5'] = {'pagina': 68, 'tema': tema}
    (src / 'practicar.json').write_text(json.dumps(datos), encoding='utf-8')
    img = tmp_path / 'docs' / 'respuestas' / 'img' / 'cap02'
    img.mkdir(parents=True)
    for n in (60, 61, 62):
        (img / f'fig-2-{n}.png').write_bytes(_png(200, 100))
    # La figura 2.61 ya está en el mazo, con otro recorte: se usa esa y no se sobrescribe.
    (tmp_path / 'slides' / 'img' / 'cap02').mkdir(parents=True)
    (tmp_path / 'slides' / 'img' / 'cap02' / 'fig-2-61.png').write_bytes(_png(300, 150))
    return src


def test_practicar_lee_la_columna_para_empezar():
    from coursetools.practicar import problemas_de_la_tabla

    assert problemas_de_la_tabla(_MAZO) == [
        ('2.1', '2.2 Ley de Ohm'),
        ('2.2', '2.2 Ley de Ohm'),
        ('2.5', 'Problemas de mayor extensión'),
    ]
    # Con números ya enlazados, o con una sola columna «Problemas», también.
    enlazado = _APUNTES.replace('| 2.1, 2.2 |', '| [2.1](../respuestas/cap02-leyes.md#p2-1), 2.2 |')
    assert [p for p, _ in problemas_de_la_tabla(enlazado)] == ['2.1', '2.2', '2.5']
    solo = '## Para practicar\n\n| Sección | Problemas |\n|---|---|\n| 1.3 Carga | 1.1, 1.2 |\n'
    assert problemas_de_la_tabla(solo) == [('1.1', '1.3 Carga'), ('1.2', '1.3 Carga')]
    # Sin la columna (un mazo con viñetas) no hay problemas: se usan los de los apuntes.
    assert problemas_de_la_tabla('## Para practicar\n\n- 3.1 a 3.32.\n') == []


def test_practicar_reparte_parejo_y_lo_que_entra():
    from coursetools import practicar

    chicas = {f'1.{n}': [f'1.{n}'] for n in range(1, 21)}
    tamanos = {f'1.{n}': (300, 200) for n in range(1, 21)}
    grupos = practicar.repartir(list(chicas), chicas, tamanos)
    assert sorted(len(g) for g in grupos) == [6, 7, 7]
    assert [p for g in grupos for p in g] == list(chicas)
    # Una figura grande ocupa su diapositiva; una enorme se achica hasta entrar sola.
    tamanos['1.3'] = (1500, 700)
    tamanos['1.4'] = (3000, 2000)
    grupos = practicar.repartir(list(chicas)[:6], chicas, tamanos)
    assert ['1.4'] in grupos
    assert all(practicar.entra(g, chicas, tamanos) for g in grupos if len(g) > 1)
    ancho, alto, _, escala = practicar.celda(['1.4'], tamanos)
    assert escala < practicar.ESCALA
    assert ancho <= practicar.ANCHO_CELDA
    assert alto <= practicar.ALTO_UTIL


def test_practicar_escribe_el_mazo_y_los_apuntes(tmp_path, monkeypatch):
    from coursetools import practicar

    monkeypatch.setattr(practicar, 'ROOT', tmp_path)
    _capitulo_de_prueba(tmp_path)
    practicar.main(['cap02'])
    mazo = (tmp_path / 'slides' / 'cap02-leyes.qmd').read_text(encoding='utf-8')
    assert mazo.startswith(_MAZO + '\n<!-- practicar:inicio -->\n')
    assert mazo.endswith('<!-- practicar:fin -->\n')
    assert '## Para practicar: las figuras (1 de 1)' in mazo
    enlace = '../respuestas/cap02-leyes/#p2-1'
    assert '![Figura 2.60 del libro, del problema 2.1.](img/cap02/fig-2-60.png){width="130"' in mazo
    assert f']({enlace}){{style="display: inline-block' in mazo
    # La 2.61 se dibuja con el tamaño del recorte del mazo (300 px); la 2.62 se copió desde las respuestas.
    assert 'fig-2-61.png){width="195"' in mazo
    assert (tmp_path / 'slides' / 'img' / 'cap02' / 'fig-2-61.png').read_bytes() == _png(300, 150)
    assert (tmp_path / 'slides' / 'img' / 'cap02' / 'fig-2-62.png').read_bytes() == _png(200, 100)
    assert '[Sin figura: [2.5](../respuestas/cap02-leyes/#p2-5).]' in mazo
    assert 'Problemas 2.1 a 2.5, pp. 67–68.' in mazo
    assert 'Este grupo reúne problemas de «2.2 Ley de Ohm» y «mayor extensión».' in mazo
    assert '2.2: una frase propia de ocho palabras sobre el problema.' in mazo
    apuntes = (tmp_path / 'docs' / 'apuntes' / 'cap02-leyes.md').read_text(encoding='utf-8')
    fila = '| 2.2 Ley de Ohm | [2.1](../respuestas/cap02-leyes.md#p2-1), [2.2](../respuestas/cap02-leyes.md#p2-2) |'
    assert fila + ' 2.1 a 2.4 |' in apuntes
    assert 'Texto que sigue a la tabla: 2.1.' in apuntes
    # Correrlo de nuevo no cambia nada; todo queda con fin de línea LF.
    practicar.main(['cap02'])
    assert (tmp_path / 'slides' / 'cap02-leyes.qmd').read_text(encoding='utf-8') == mazo
    assert (tmp_path / 'docs' / 'apuntes' / 'cap02-leyes.md').read_text(encoding='utf-8') == apuntes
    assert b'\r' not in (tmp_path / 'slides' / 'cap02-leyes.qmd').read_bytes()
    assert b'\r' not in (tmp_path / 'docs' / 'apuntes' / 'cap02-leyes.md').read_bytes()


def test_practicar_titula_sin_figura_la_diapositiva_que_no_tiene_ninguna():
    from coursetools import practicar

    datos = {p: {'pagina': 70, 'tema': 'una frase propia de ocho palabras sobre el problema'} for p in ('2.7', '2.8')}
    secciones = {'2.7': '2.5 Divisores', '2.8': '2.5 Divisores'}
    sin = practicar.bloque('cap02', 'cap02-leyes', ['2.7', '2.8'], secciones, {}, {}, datos)
    assert '## Para practicar: sin figura (1 de 1)' in sin
    assert 'las figuras' not in sin
    con = practicar.bloque(
        'cap02', 'cap02-leyes', ['2.7', '2.8'], secciones, {'2.7': ['2.60']}, {'2.60': (200, 100)}, datos
    )
    assert '## Para practicar: las figuras (1 de 1)' in con


def test_practicar_reemplaza_el_bloque_antes_de_la_diapositiva_siguiente():
    from coursetools.practicar import poner_bloque

    texto = '## Para practicar\n\nTabla.\n\n## Otra\n\nAlgo.\n'
    nuevo = '<!-- practicar:inicio -->\nA\n<!-- practicar:fin -->\n'
    primero = poner_bloque(texto, nuevo)
    assert primero == '## Para practicar\n\nTabla.\n\n' + nuevo + '\n## Otra\n\nAlgo.\n'
    segundo = poner_bloque(primero, nuevo.replace('A', 'B'))
    assert segundo == primero.replace('\nA\n', '\nB\n')


def test_practicar_falla_sin_respuesta_o_sin_tema(tmp_path, monkeypatch):
    import json

    from coursetools import practicar

    monkeypatch.setattr(practicar, 'ROOT', tmp_path)
    src = _capitulo_de_prueba(tmp_path)
    respuestas = tmp_path / 'docs' / 'respuestas' / 'cap02-leyes.md'
    respuestas.write_text(respuestas.read_text(encoding='utf-8').replace('p2-5', 'p2-6'), encoding='utf-8')
    with pytest.raises(ValueError, match='sin fila en la página de respuestas: 2.5'):
        practicar.main(['cap02'])
    respuestas.write_text(respuestas.read_text(encoding='utf-8').replace('p2-6', 'p2-5'), encoding='utf-8')
    datos = json.loads((src / 'practicar.json').read_text(encoding='utf-8'))
    datos['2.2']['tema'] = ''
    (src / 'practicar.json').write_text(json.dumps(datos), encoding='utf-8')
    with pytest.raises(ValueError, match='sin página o tema en practicar.json: 2.2'):
        practicar.main(['cap02'])
    assert (tmp_path / 'slides' / 'cap02-leyes.qmd').read_text(encoding='utf-8') == _MAZO


def test_practicar_paginas_del_libro(tmp_path, monkeypatch):
    from coursetools import practicar

    monkeypatch.setattr(practicar, 'ROOT', tmp_path)
    paginas = tmp_path / 'book' / 'work' / 'cap07' / 'pages'
    paginas.mkdir(parents=True)
    # Antes del encabezado «Problemas» no cuenta nada; en su página quedan preguntas de repaso (7.7) que vienen
    # antes en el texto que el problema 7.1, y un rótulo «7.5 V» de una figura.
    (paginas / 'p0328.txt').write_text('7.2 Halle algo del texto.\n', encoding='utf-8')
    texto = 'Problemas\n7.7\nEn relación con la pregunta.\n7.1\nHalle i.\n7.5 V\n*7.3 Calcule v.\n'
    (paginas / 'p0329.txt').write_text(texto, encoding='utf-8')
    (paginas / 'p0330.txt').write_text('7.4\na) Halle v.\n7.7\nSuponiendo que\n', encoding='utf-8')
    assert practicar.paginas_del_libro('cap07') == {'7.1': 301, '7.3': 301, '7.4': 302, '7.7': 302}
