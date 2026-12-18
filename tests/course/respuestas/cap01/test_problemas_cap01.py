"""Pruebas de los archivos sueltos de los problemas del capítulo 1 (problemas/problema_1_N.{py,m,cir}).

problema_1_N() de soluciones_cap01.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo que
imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números. Cada problema tiene su .py y
su .m; el .cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas (1.18 a 1.20).

Dos problemas dan la misma magnitud en varias unidades ('t [s]', 't [h]', 't [días]' en 1.32; 'W [MJ]', 'W [kWh]' en
1.38): la lectura común de la salida toma, para cada clave, la línea de su nombre que termina en su unidad.
"""

import pathlib

import pytest
import soluciones_cap01 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap01' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_1_{n}.cir').exists()]


def esperado(n):
    """Las respuestas de problema_1_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_1_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_1_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_1_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', s.PROBLEMAS)
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_1_{n}.py', esperado(n))


@pytest.mark.parametrize('n', s.PROBLEMAS)
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_1_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_1_{n}.cir', esperado(n))
