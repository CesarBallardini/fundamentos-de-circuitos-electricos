"""Pruebas de los ayudantes comunes de los esquemas de circuitos (tools/graficas/esquemas.py).

Necesitan schemdraw, del grupo graficas; el trabajo test de CI no lo instala, y allí el módulo se salta:
uv run --frozen --group graficas pytest tests/test_esquemas.py -q -p no:xdist
"""

import pathlib
import sys

import pytest

pytest.importorskip('schemdraw')

# Los scripts de las gráficas importan esquemas desde su propia carpeta, que no está en el pythonpath de pytest.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'tools' / 'graficas'))
from esquemas import NARANJA, NOTA, corriente, dibujo, elm, guardar, ohm, secundario, tierra  # noqa: E402
from PIL import Image  # noqa: E402


def test_guardar_escribe_el_mismo_png_en_cada_destino(tmp_path):
    destinos = [tmp_path / 'diapositivas', tmp_path / 'apuntes']
    for carpeta in destinos:
        carpeta.mkdir()
    with dibujo() as d:
        elm.Resistor().right().label('$R$')
    guardar(d, destinos, 'esquema-prueba')
    pngs = [carpeta / 'esquema-prueba.png' for carpeta in destinos]
    assert sorted(tmp_path.rglob('*.*')) == sorted(pngs)
    assert pngs[0].read_bytes() == pngs[1].read_bytes()
    with Image.open(pngs[0]) as imagen:
        assert imagen.format == 'PNG'
        # 150 ppp, como las gráficas; el PNG guarda la resolución en puntos por metro y vuelve redondeada.
        assert imagen.info['dpi'] == pytest.approx((150, 150), abs=0.1)


@pytest.mark.parametrize(('sentido', 'fin'), [('right', (1.3, 0)), ('up', (0.5, 0.8))])
def test_corriente_no_mueve_la_posicion_actual(sentido, fin):
    with dibujo() as d:
        elm.Line().right().length(2)
        flecha = corriente(d, (0.5, 0), sentido)
        siguiente = elm.Line().up()
    # El elemento siguiente arranca donde terminó el conductor, no en la punta de la flecha.
    assert siguiente.start == pytest.approx((2, 0))
    assert flecha.start == pytest.approx((0.5, 0))
    assert flecha.end == pytest.approx(fin)
    assert flecha.params['color'] == NARANJA


def test_tierra_rotula_el_nodo_de_referencia_abajo_a_la_derecha():
    with dibujo() as d:
        tierra(1, 2)
    simbolo, rotulo = d.elements
    assert isinstance(simbolo, elm.Ground)
    assert simbolo.start == pytest.approx((1, 2))
    assert isinstance(rotulo, elm.Label)
    assert rotulo.absanchors['xy'] == pytest.approx((1.6, 1.3))


def test_tierra_con_x_rotulo_corre_el_rotulo():
    with dibujo() as d:
        tierra(1, 2, x_rotulo=3)
    assert d.elements[1].absanchors['xy'] == pytest.approx((3, 1.3))


def test_tierra_sin_rotulo_dibuja_solo_el_simbolo():
    with dibujo() as d:
        tierra(1, 2, rotulo=None)
    assert [type(e) for e in d.elements] == [elm.Ground]


def test_secundario_va_en_gris_a_16_pt_salvo_que_se_pida_otro_tamano():
    with dibujo():
        comun = secundario(1, 2, 'carga')
        ancho = secundario(1, 2, 'carga', fontsize=20)
    assert comun.absanchors['xy'] == pytest.approx((1, 2))
    (rotulo,) = comun._userlabels
    assert (rotulo.label, rotulo.color, rotulo.fontsize) == ('carga', NOTA['color'], 16)
    assert ancho._userlabels[0].fontsize == 20


@pytest.mark.parametrize(
    ('valor', 'reactiva', 'esperado'),
    [(9.6, False, '9.6 Ω'), (200, False, '200 Ω'), (32.0, True, '$j32$ Ω'), (12.5, True, '$j12.5$ Ω')],
)
def test_ohm_rotula_resistencias_y_reactancias(valor, reactiva, esperado):
    assert ohm(valor, reactiva) == esperado
