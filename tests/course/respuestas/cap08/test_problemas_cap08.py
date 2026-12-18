"""Pruebas de los archivos sueltos de los problemas del capítulo 8 (problemas/problema_8_N.{py,m,cir}).

problema_8_N() de soluciones_cap08.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo que
imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números, y las mismas fórmulas como
texto. Cada problema tiene su .py y su .m; el .cir, sólo si tiene un circuito cuya simulación calcula alguna de las
respuestas. Las netlists son transitorios (.tran con .meas): el valor inicial se mide apenas después de la maniobra
y el final cuando la respuesta natural ya se extinguió, así que se comparan con una tolerancia propia.
"""

import pathlib

import pytest
import soluciones_cap08 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap08' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_8_{n}.cir').exists()]

# Tolerancia relativa de cada netlist frente a la solución (por omisión, 1e-4).
TOLERANCIA_SPICE = {}


def esperado(n):
    """Las respuestas de problema_8_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_8_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_8_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_8_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_8_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_8_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_8_{n}.cir', esperado(n), rel=TOLERANCIA_SPICE.get(n, 1e-4))
