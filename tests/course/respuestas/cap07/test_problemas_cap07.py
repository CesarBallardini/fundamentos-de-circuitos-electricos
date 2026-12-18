"""Pruebas de los archivos sueltos de los problemas del capítulo 7 (problemas/problema_7_N.{py,m,cir}).

problema_7_N() de soluciones_cap07.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo que
imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números, y las mismas fórmulas en las
respuestas que son funciones del tiempo (texto). Cada problema tiene su .py y su .m; el .cir, sólo si tiene un
circuito cuya simulación calcula alguna de las respuestas. Un .tran mide con el paso de tiempo de la simulación:
sus respuestas se comparan con tolerancia relativa 2e-3.
"""

import pathlib
import re

import pytest
import soluciones_cap07 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap07' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_7_{n}.cir').exists()]


def esperado(n):
    """Las respuestas de problema_7_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_7_{n}')().items() if k not in ('metodo', 'nota')}


def tolerancia_spice(n):
    """2e-3 para un .tran (el paso de tiempo limita la medición), 1e-6 para un .op."""
    texto = (CARPETA / f'problema_7_{n}.cir').read_text(encoding='utf-8')
    return 2e-3 if re.search(r'(?im)^\s*\.tran\b', texto) else 1e-6


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_7_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_7_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_7_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_7_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_7_{n}.cir', esperado(n), rel=tolerancia_spice(n))
