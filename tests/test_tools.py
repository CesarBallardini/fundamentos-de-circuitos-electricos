"""Pruebas de las herramientas de conversión del PDF (tools/)."""

import re

import pymupdf
import pytest

from extract_pages import is_decoration, merge
from fix_pdf_unicode import BY_FONT, MATHPI, cmap, table_for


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
    assert table_for(font)[key] == expected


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


def test_formatear_respuestas():
    from generar_respuestas import formatear, respuesta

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


def test_pagina_de_respuestas():
    import types

    from generar_respuestas import pagina

    modulo = types.SimpleNamespace(
        TITULO='Leyes básicas',
        SECCIONES={'2.2': range(1, 2), '2.3 y 2.4': range(2, 3), 'Mayor extensión': range(3, 4)},
        problema_2_1=lambda: {'R [Ω]': 10.0, 'metodo': 'Ley de Ohm'},
        problema_2_2=lambda: {'P [W]': 2.0, 'metodo': 'P = VI', 'nota': 'una de varias'},
        problema_2_3=lambda: {'R_1 [Ω]': 1e3, 'metodo': 'Diseño'},
    )
    texto = pagina(modulo, 'cap02')
    assert texto.startswith('# Respuestas del capítulo 2: Leyes básicas')
    assert '| 2.1 | R = 10 Ω | Ley de Ohm |' in texto
    assert '| 2.2 | P = 2 W | P = VI *Nota: una de varias* |' in texto
    assert '## Sección 2.2' in texto
    assert '## Secciones 2.3 y 2.4' in texto
    assert '## Mayor extensión' in texto
    assert '| 2.3 | R_1 = 1000 Ω | Diseño |' in texto
    assert 'Las magnitudes van en unidades del SI.' in texto
    assert 'fasores' not in texto
    modulo.problema_2_1 = lambda: {'R [Ω]': 10.0, 'metodo': '$\frac{V}{I}$'}
    with pytest.raises(ValueError, match='carácter de control'):
        pagina(modulo, 'cap02')
