"""Pruebas de las piezas de coursetools.recortar_figuras_problemas que no cubre test_tools.py."""

import json

import pymupdf
import pytest

from coursetools import recortar_figuras_problemas as recortar
from coursetools.recortar_figuras_problemas import Renglon


def _renglon(texto, x, base, fuente='Times-Roman', mitad=300):
    """Un renglón de una sola tira de letra de 9 pt, con su línea de base en `base`."""
    tira = {'text': texto, 'font': fuente, 'size': 9.0, 'origin': (x, base)}
    return Renglon(1, {'bbox': (x, base - 8, x + 6 * len(texto), base + 2), 'spans': [tira]}, mitad)


def test_orden_y_pies_sin_problemas():
    assert sorted(['2.10', '2.9', '10.1'], key=recortar.clave_numerica) == ['2.9', '2.10', '10.1']
    assert recortar.problemas_del_pie('Circuito del ejemplo.') == []
    assert recortar.problemas_del_pie('Para los problemas 2.30, 2.31 y 2.32.') == ['2.30', '2.31', '2.32']


def test_columna_y_cercania():
    assert recortar.columna(100, 300) == (0, 300)
    assert recortar.columna(300, 300) == (300, 600)
    cuadro = pymupdf.Rect(0, 0, 10, 10)
    cable = pymupdf.Rect(15, 5, 30, 5)  # un cable recto: alto nulo, pero cuenta por sus coordenadas
    assert recortar.cerca(cuadro, cable, 8)
    assert not recortar.cerca(cuadro, cable, 4)


def test_grupos_por_contacto_transitivo():
    rects = [
        pymupdf.Rect(0, 0, 10, 10),
        pymupdf.Rect(100, 100, 110, 110),
        pymupdf.Rect(15, 0, 25, 10),
        pymupdf.Rect(30, 0, 40, 10),  # toca al tercero, que toca al primero: el mismo grupo
    ]
    assert sorted(sorted(g) for g in recortar.grupos(rects, 8)) == [[0, 2, 3], [1]]
    assert sorted(sorted(g) for g in recortar.grupos(rects, 2)) == [[0], [1], [2], [3]]


def test_es_icono():
    piezas = [(pymupdf.Rect(x, 0, x + 12, 12), True) for x in (0, 14, 28)]
    assert recortar.es_icono(piezas)
    assert not recortar.es_icono([*piezas[:2], (piezas[2][0], False)])  # una pieza con trazo: es un dibujo
    ancho = [*piezas, (pymupdf.Rect(60, 0, 72, 12), True)]  # 72 pt de ancho: más que 3 × ICONO_PT
    assert not recortar.es_icono(ancho)


def test_orden_de_lectura_por_columna_y_renglon():
    a = _renglon('a', 60, 100)
    antes = _renglon('antes', 20, 101)  # misma línea de base que «a» (±2 pt), más a la izquierda
    b = _renglon('b', 60, 200)
    c = _renglon('c', 400, 50)  # columna derecha: después de toda la izquierda aunque esté más arriba
    assert [r.texto for r in recortar.orden_de_lectura([c, b, a, antes])] == ['antes', 'a', 'b', 'c']


def test_leyenda_termina_en_un_salto_o_en_negrita():
    lineas = [
        _renglon('Figura 2.5', 60, 100, 'Times-Bold'),
        _renglon('Para el problema 2.1', 60, 110),
        _renglon('y el 2.2.', 60, 120),
        _renglon('2.3', 60, 132, 'Times-Bold'),  # el número del problema siguiente
        _renglon('Halle i.', 80, 142),
    ]
    assert lineas[0].pie() == '2.5'
    assert recortar.leyenda(lineas, 0) == lineas[1:3]
    lejos = [lineas[0], _renglon('Texto lejano.', 60, 140)]  # 40 pt más abajo: no es leyenda
    assert recortar.leyenda(lejos, 0) == []
    otra_columna = [lineas[0], _renglon('Para el problema 2.1', 360, 110)]
    assert recortar.leyenda(otra_columna, 0) == []


def test_manifiesto_y_ajustes(tmp_path, monkeypatch):
    monkeypatch.setattr(recortar, 'ROOT', tmp_path)
    trabajo = tmp_path / 'book' / 'work' / 'cap02'
    trabajo.mkdir(parents=True)
    (trabajo / 'manifest.json').write_text(json.dumps({'key': 'cap02', 'pdf_pages': [52, 94]}), encoding='utf-8')
    assert recortar.paginas_del_capitulo('cap02') == [52, 94]
    assert recortar.ajustes('cap02') == {}
    src = tmp_path / 'src' / 'course' / 'respuestas' / 'cap02'
    src.mkdir(parents=True)
    a_mano = {'problemas': {'2.30': ['2.94']}, 'notas': {'2.30': 'el pie nombra otro'}}
    (src / 'figuras_ajustes.json').write_text(json.dumps(a_mano), encoding='utf-8')
    assert recortar.ajustes('cap02') == a_mano


def test_elementos_sin_decoraciones_y_con_rellenos_marcados():
    doc = pymupdf.open()
    pagina = doc.new_page(width=600, height=800)
    pagina.draw_line((50, 700), (400, 700))  # filete: decoración
    pagina.draw_rect(pymupdf.Rect(100, 100, 110, 110), color=None, fill=(0, 0, 0))  # relleno chico sin trazo
    pagina.draw_rect(pymupdf.Rect(200, 200, 300, 260))  # un dibujo con trazo
    piezas = sorted(recortar.elementos(pagina), key=lambda p: p[0].x0)
    assert [relleno for _, relleno in piezas] == [True, False]
    assert piezas[0][0].contains(pymupdf.Rect(100, 100, 110, 110))
    assert piezas[1][0].contains(pymupdf.Rect(200, 200, 300, 260))


def test_recuadro_de_la_franja():
    doc = pymupdf.open()
    pagina = doc.new_page(width=600, height=800)
    assert recortar.recuadro(pagina, [], 0, 300, 90, 400) is None
    pagina.draw_rect(pymupdf.Rect(80, 100, 200, 150))
    pagina.draw_rect(pymupdf.Rect(80, 500, 200, 550))  # debajo del pie: es de otra figura
    rect = recortar.recuadro(pagina, [], 0, 300, 98, 400)
    assert rect is not None
    # El margen MARGEN_PT alrededor del dibujo, salvo arriba: no pasa del texto de encima (98 pt).
    assert rect.y0 == pytest.approx(98.5)
    assert rect.x0 == pytest.approx(80 - recortar.MARGEN_PT, abs=1)
    assert rect.x1 == pytest.approx(200 + recortar.MARGEN_PT, abs=1)
    assert rect.y1 == pytest.approx(150 + recortar.MARGEN_PT, abs=1)
    # En la otra columna no hay nada.
    assert recortar.recuadro(pagina, [], 300, 600, 60, 400) is None
