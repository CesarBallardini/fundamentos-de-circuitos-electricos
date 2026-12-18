"""Pruebas de los archivos sueltos de los problemas del capítulo 12 (problemas/problema_12_N.{py,m,cir}).

problema_12_N() de soluciones_cap12.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo que
imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números. Cada problema tiene su .py y
su .m; el .cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas.
"""

import pathlib

import pytest
import soluciones_cap12 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap12' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_12_{n}.cir').exists()]
# Tolerancia de la simulación cuando no es la de siempre (1e-6): una fuente en delta cuya corriente interna se mide
# lleva 1 mΩ en serie con cada fuente, que cambia las corrientes en la cuarta cifra.
REL_SPICE = {62: 1e-3}


def esperado(n):
    """Las respuestas de problema_12_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_12_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_12_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_12_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_12_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_12_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_12_{n}.cir', esperado(n), rel=REL_SPICE.get(n, 1e-6))
