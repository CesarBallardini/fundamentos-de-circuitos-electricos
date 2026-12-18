"""Pruebas de coursetools.practicar que no cubre test_tools.py: las piezas del bloque, la tabla y las páginas."""

import json
import struct

import pytest

from coursetools import practicar
from coursetools.practicar import FIN, INICIO


def _png(ancho, alto):
    """Lo mínimo de un PNG para leer su tamaño: la firma y el encabezado IHDR."""
    return b'\x89PNG\r\n\x1a\n' + struct.pack('>I', 13) + b'IHDR' + struct.pack('>II', ancho, alto) + bytes(9)


TABLA = """## Para practicar

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 2.2 Ley de Ohm | 2.1, [2.2](otra.md#p2-2) | 2.1 a 2.4 |
| 2.3 Nodos | 2.7 | 2.7 a 2.9 |

| Otra | tabla |
|--|--|
| 9.9 | 9.9 |
"""


def test_orden_ancla_y_nombre_de_figura():
    assert sorted(['4.10', '4.9', '4.1'], key=practicar.clave_numerica) == ['4.1', '4.9', '4.10']
    assert practicar.ancla('4.10') == 'p4-10'
    assert practicar.nombre_de_figura('4.78') == 'fig-4-78.png'


def test_tamano_png(tmp_path):
    imagen = tmp_path / 'fig.png'
    imagen.write_bytes(_png(300, 150))
    assert practicar.tamano_png(imagen) == (300, 150)
    otra = tmp_path / 'fig.gif'
    otra.write_bytes(b'GIF89a' + bytes(30))
    with pytest.raises(ValueError, match='no es una imagen PNG'):
        practicar.tamano_png(otra)


def test_seccion_para_practicar():
    texto = '## A\n\nAlgo.\n\n## Para practicar\n\nTabla.\n\n### Sub\n\nMás.\n\n## B\n'
    inicio, fin = practicar.seccion_para_practicar(texto) or (0, 0)
    # Un título de nivel 3 no la corta; uno de nivel 2 sí.
    assert texto[inicio:fin] == '## Para practicar\n\nTabla.\n\n### Sub\n\nMás.\n\n'
    # La marca del bloque generado también la corta; sin nada después, llega al final.
    con_bloque = f'## Para practicar\n\nTabla.\n\n{INICIO}\nx\n{FIN}\n'
    assert practicar.seccion_para_practicar(con_bloque) == (0, con_bloque.index(INICIO))
    assert practicar.seccion_para_practicar('## Para practicar\n\nT.\n') == (0, len('## Para practicar\n\nT.\n'))
    assert practicar.seccion_para_practicar('## Para empezar\n') is None


def test_tabla_lee_solo_la_primera_y_da_el_lugar_de_cada_fila():
    datos = practicar.tabla(TABLA)
    assert datos is not None
    encabezado, filas, lugares = datos
    assert encabezado == ['Sección', 'Para empezar', 'Todos']
    assert filas == [['2.2 Ley de Ohm', '2.1, [2.2](otra.md#p2-2)', '2.1 a 2.4'], ['2.3 Nodos', '2.7', '2.7 a 2.9']]
    assert [TABLA[a:b] for a, b in lugares] == [
        '| 2.2 Ley de Ohm | 2.1, [2.2](otra.md#p2-2) | 2.1 a 2.4 |',
        '| 2.3 Nodos | 2.7 | 2.7 a 2.9 |',
    ]
    assert practicar.tabla('Sin tabla.\n') is None


def test_columna_recomendada():
    assert practicar.columna_recomendada(['Sección', 'Problemas', 'Para empezar']) == 2
    assert practicar.columna_recomendada(['Sección', 'Problemas']) == 1
    assert practicar.columna_recomendada(['Sección', 'Todos']) is None


def test_quitar_bloque():
    assert practicar.quitar_bloque('A\n\nB\n') == 'A\n\nB\n'
    assert practicar.quitar_bloque(f'A\n\n{INICIO}\nx\n{FIN}\n\nB\n') == 'A\n\nB\n'
    assert practicar.quitar_bloque(f'A\n\n{INICIO}\nx\n{FIN}\n') == 'A\n'


def test_poner_bloque_al_final_y_sin_la_diapositiva():
    nuevo = f'{INICIO}\nA\n{FIN}\n'
    assert practicar.poner_bloque('## Para practicar\n\nT.\n', nuevo) == '## Para practicar\n\nT.\n\n' + nuevo
    with pytest.raises(ValueError, match='Para practicar'):
        practicar.poner_bloque('## Resumen\n\nT.\n', nuevo)


def test_enlazar_apuntes_toca_solo_los_numeros_sueltos_de_la_columna():
    texto = practicar.enlazar_apuntes(TABLA, 'cap02-leyes')
    fila = '| 2.2 Ley de Ohm | [2.1](../respuestas/cap02-leyes.md#p2-1), [2.2](otra.md#p2-2) | 2.1 a 2.4 |'
    assert fila in texto
    assert '| 2.3 Nodos | [2.7](../respuestas/cap02-leyes.md#p2-7) | 2.7 a 2.9 |' in texto
    # La segunda tabla no es la de «Para practicar».
    assert texto.endswith('| 9.9 | 9.9 |\n')
    # Sin la sección, o sin la columna recomendada, el texto no cambia.
    assert practicar.enlazar_apuntes(TABLA.replace('Para practicar', 'Otra'), 'x') == TABLA.replace(
        'Para practicar', 'Otra'
    )
    sin_columna = TABLA.replace('Para empezar', 'Fáciles')
    assert practicar.enlazar_apuntes(sin_columna, 'x') == sin_columna


def test_problemas_recomendados_de_los_apuntes_si_el_mazo_no_tiene_la_columna(tmp_path, monkeypatch):
    monkeypatch.setattr(practicar, 'ROOT', tmp_path)
    (tmp_path / 'slides').mkdir()
    (tmp_path / 'slides' / 'cap02-leyes.qmd').write_text('## Para practicar\n\n- 2.1 a 2.9.\n', encoding='utf-8')
    (tmp_path / 'docs' / 'apuntes').mkdir(parents=True)
    (tmp_path / 'docs' / 'apuntes' / 'cap02-leyes.md').write_text(TABLA, encoding='utf-8')
    assert practicar.problemas_recomendados('cap02') == [
        ('2.1', '2.2 Ley de Ohm'),
        ('2.2', '2.2 Ley de Ohm'),
        ('2.7', '2.3 Nodos'),
    ]
    (tmp_path / 'slides' / 'cap02-leyes.qmd').write_text(TABLA.replace('2.7 |', '2.8 |', 1), encoding='utf-8')
    assert [p for p, _ in practicar.problemas_recomendados('cap02')] == ['2.1', '2.2', '2.8']


def test_archivo_falla_si_no_hay(tmp_path, monkeypatch):
    monkeypatch.setattr(practicar, 'ROOT', tmp_path)
    (tmp_path / 'slides').mkdir()
    (tmp_path / 'slides' / 'cap02-leyes.qmd').write_text('', encoding='utf-8')
    assert practicar.archivo('slides', 'cap02', 'qmd') == tmp_path / 'slides' / 'cap02-leyes.qmd'
    with pytest.raises(FileNotFoundError, match='cap03'):
        practicar.archivo('slides', 'cap03', 'qmd')


def test_alto_sin_figura():
    assert practicar.alto_sin_figura([]) == 0
    assert practicar.alto_sin_figura(['2.1']) == practicar.ALTO_SIN_FIGURA
    # Treinta números no entran en un renglón de ANCHO_UTIL: ocupan dos.
    muchos = [f'2.{n}' for n in range(10, 40)]
    assert practicar.alto_sin_figura(muchos) == practicar.ALTO_SIN_FIGURA + practicar.ALTO_RENGLON


def test_alto_de_la_grilla_pasa_a_otra_fila_lo_que_no_entra():
    fila = 100 + practicar.SEPARACION_Y
    assert practicar.alto_de_la_grilla([]) == 0
    assert practicar.alto_de_la_grilla([(500, 100), (500, 100)]) == fila
    assert practicar.alto_de_la_grilla([(500, 100), (500, 100), (500, 100)]) == 2 * fila
    assert practicar.alto_de_la_grilla([(500, 100), (500, 300)]) == 300 + practicar.SEPARACION_Y


def test_celda_lado_a_lado_o_apiladas():
    escala = practicar.ESCALA
    tamanos = {'a': (300, 100), 'b': (200, 150), 'c': (1000, 100), 'd': (1000, 100)}
    ancho, alto, apiladas, k = practicar.celda(['a', 'b'], tamanos)
    assert (apiladas, k) == (False, escala)
    assert ancho == pytest.approx(500 * escala + practicar.SEPARACION_FIGURAS)
    assert alto == pytest.approx(150 * escala + practicar.ALTO_ROTULO)
    # Dos figuras de 1000 px no entran lado a lado en ANCHO_CELDA: van una encima de la otra, sin achicarse.
    ancho, alto, apiladas, k = practicar.celda(['c', 'd'], tamanos)
    assert (apiladas, k) == (True, escala)
    assert ancho == pytest.approx(1000 * escala)
    assert alto == pytest.approx(200 * escala + practicar.ALTO_ROTULO)
    celda = practicar.celda_markdown('cap02', '2.1', ['c', 'd'], tamanos, '../r/#p2-1')
    assert celda.count('display: block; margin-inline: auto') == 2
    assert f'(img/cap02/fig-c.png){{width="{round(1000 * escala)}"' in celda
    assert celda.startswith('[[2.1]{style=') and '](../r/#p2-1){style="display: inline-block' in celda
    assert 'display: block; margin-inline' not in practicar.celda_markdown('cap02', '2.1', ['a', 'b'], tamanos, '#')


def test_lista_y_rango_de_paginas():
    assert practicar.lista(['a']) == 'a'
    assert practicar.lista(['a', 'b']) == 'a y b'
    assert practicar.lista(['a', 'b', 'c']) == 'a, b y c'
    assert practicar.rango_de_paginas([162]) == 'p. 162'
    assert practicar.rango_de_paginas([164, 162, 163]) == 'pp. 162–164'


def test_notas_con_demasiadas_palabras_fallan():
    secciones = {'2.1': '2.2 Ley de Ohm'}
    figuras = {'2.1': ['2.60']}
    datos = {'2.1': {'pagina': 67, 'tema': 'una frase propia de ocho palabras sobre el problema'}}
    lineas = practicar.lineas_de_notas(['2.1'], secciones, datos, figuras)
    assert practicar.notas(['2.1'], secciones, datos, figuras) == '\n'.join(lineas)
    assert lineas[0] == 'Este grupo reúne problemas de «2.2 Ley de Ohm».'
    assert '2.1: una frase propia de ocho palabras sobre el problema.' in lineas
    assert any('va sola en la diapositiva' in x for x in lineas)
    datos['2.1']['tema'] = ' '.join(['palabra'] * 200)
    with pytest.raises(ValueError, match=r'notas de \d+ palabras para 2.1'):
        practicar.notas(['2.1'], secciones, datos, figuras)


def test_escribir_solo_si_cambia(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(practicar, 'ROOT', tmp_path)
    ruta = tmp_path / 'mazo.qmd'
    ruta.write_bytes(b'a\n')
    practicar.escribir(ruta, 'a\n')
    assert capsys.readouterr().out == ''
    practicar.escribir(ruta, 'b\n')
    assert capsys.readouterr().out == 'mazo.qmd: actualizado\n'
    assert ruta.read_bytes() == b'b\n'


def test_paginas_completa_practicar_json(tmp_path, monkeypatch):
    monkeypatch.setattr(practicar, 'ROOT', tmp_path)
    (tmp_path / 'slides').mkdir()
    mazo = '## Para practicar\n\n| Sección | Para empezar |\n|--|--|\n| 7.2 Circuito RC | 7.1, 7.3, 7.9 |\n'
    (tmp_path / 'slides' / 'cap07-primer-orden.qmd').write_text(mazo, encoding='utf-8')
    paginas = tmp_path / 'book' / 'work' / 'cap07' / 'pages'
    paginas.mkdir(parents=True)
    (paginas / 'p0329.txt').write_text('Problemas\n7.1 Halle i.\n7.3 Calcule v.\n', encoding='utf-8')
    src = tmp_path / 'src' / 'course' / 'respuestas' / 'cap07'
    src.mkdir(parents=True)
    (src / 'practicar.json').write_text(json.dumps({'7.3': {'pagina': 999, 'tema': 'ya escrito'}}), encoding='utf-8')
    practicar.main(['--paginas', 'cap07'])
    texto = (src / 'practicar.json').read_text(encoding='utf-8')
    # La página que ya estaba no se toca; la que no aparece en el libro queda en null; las claves, en orden.
    assert json.loads(texto) == {
        '7.1': {'pagina': 301, 'tema': ''},
        '7.3': {'pagina': 999, 'tema': 'ya escrito'},
        '7.9': {'pagina': None, 'tema': ''},
    }
    assert list(json.loads(texto)) == ['7.1', '7.3', '7.9']
    assert texto.endswith('}\n')
    assert b'\r' not in (src / 'practicar.json').read_bytes()


def test_main_sin_capitulos_recorre_las_paginas_de_respuestas(tmp_path, monkeypatch):
    monkeypatch.setattr(practicar, 'ROOT', tmp_path)
    respuestas = tmp_path / 'docs' / 'respuestas'
    respuestas.mkdir(parents=True)
    for nombre in ('cap10-senoidal.md', 'cap02-leyes.md', 'erratas-de-enunciados.md'):
        (respuestas / nombre).write_text('', encoding='utf-8')
    vistos = []
    monkeypatch.setattr(practicar, 'capitulo', vistos.append)
    practicar.main([])
    assert vistos == ['cap02', 'cap10']
