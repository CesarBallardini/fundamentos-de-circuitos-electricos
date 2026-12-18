"""Pruebas de los archivos sueltos de los problemas del capítulo 11 (problemas/problema_11_N.{py,m,cir}).

problema_11_N() de soluciones_cap11.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo
que imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números (los complejos también).
Cada problema tiene su .py y su .m; el .cir, sólo si tiene un circuito cuya simulación (un .ac de una sola
frecuencia) calcula alguna de las respuestas.
"""

import pathlib

import pytest
import soluciones_cap11 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap11' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_11_{n}.cir').exists()]


def esperado(n):
    """Las respuestas de problema_11_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_11_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_11_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_11_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_11_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_11_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_11_{n}.cir', esperado(n))
