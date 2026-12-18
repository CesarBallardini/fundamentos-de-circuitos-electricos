"""Pruebas de los archivos sueltos de los problemas del capítulo 10 (problemas/problema_10_N.{py,m,cir}).

problema_10_N() de soluciones_cap10.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo
que imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números (los fasores, como números
complejos) y los mismos textos (las funciones del tiempo y las expresiones). Cada problema tiene su .py y su .m; el
.cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas.
"""

import pathlib

import pytest
import soluciones_cap10 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap10' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_10_{n}.cir').exists()]
# Tolerancia de ngspice donde no alcanza la de las cajas (1e-6).
# 10.91 y 10.92: ngspice imprime los resultados de .meas con 6 cifras.
REL_SPICE = {91: 1e-5, 92: 1e-5}


def esperado(n):
    """Las respuestas de problema_10_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_10_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_10_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_10_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_10_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_10_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_10_{n}.cir', esperado(n), rel=REL_SPICE.get(n, 1e-6))
