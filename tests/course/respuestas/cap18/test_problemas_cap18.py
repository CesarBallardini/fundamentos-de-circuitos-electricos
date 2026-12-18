"""Pruebas de los archivos sueltos de los problemas del capítulo 18 (problemas/problema_18_N.{py,m,cir}).

problema_18_N() de soluciones_cap18.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo que
imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números, y los mismos textos donde la
respuesta es una expresión. Cada problema tiene su .py y su .m; el .cir, sólo si tiene un circuito cuya simulación
calcula alguna de las respuestas numéricas (18.40, 18.44, 18.49, 18.51 y 18.60).
"""

import pathlib

import pytest
import soluciones_cap18 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap18' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_18_{n}.cir').exists()]
# Tolerancia de ngspice en los transitorios: paso de 1 ms y las seis cifras que imprime .meas; la energía de 18.51
# es la integral (trapecios) de i² sobre 40 s.
TOL_SPICE = {40: 1e-5, 44: 1e-5, 51: 1e-4}


def esperado(n):
    """Las respuestas de problema_18_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_18_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_18_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_18_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}
    assert CON_CIRCUITO == [40, 44, 49, 51, 60]


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_18_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_18_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_18_{n}.cir', esperado(n), rel=TOL_SPICE.get(n, 1e-6))
