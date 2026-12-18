"""Pruebas de los archivos sueltos de los problemas del capítulo 16 (problemas/problema_16_N.{py,m,cir}).

problema_16_N() de soluciones_cap16.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo
que imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números y los mismos textos. Cada
problema tiene su .py y su .m; el .cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas
(los valores de una función del tiempo en uno o dos instantes, medidos con un .tran y líneas .meas).
"""

import pathlib

import pytest
import soluciones_cap16 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap16' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_16_{n}.cir').exists()]
# Un .tran de ngspice integra con paso finito y reemplaza los impulsos por pulsos de 1 µs: tolerancia relativa.
REL_SPICE = 1e-4


def esperado(n):
    """Las respuestas de problema_16_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_16_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_16_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_16_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_16_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_16_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_16_{n}.cir', esperado(n), rel=REL_SPICE)
