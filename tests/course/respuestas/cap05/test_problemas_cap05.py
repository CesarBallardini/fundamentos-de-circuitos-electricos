"""Pruebas de los archivos sueltos de los problemas del capítulo 5 (problemas/problema_5_N.{py,m,cir}).

problema_5_N() de soluciones_cap05.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo que
imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números. Cada problema tiene su .py y
su .m; el .cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas. En las netlists el
amplificador ideal es una fuente controlada de ganancia 10⁶, que se aparta del ideal en una parte en 10⁵ o menos;
con ganancias de lazo cerrado grandes, algo más.
"""

import pathlib

import pytest
import soluciones_cap05 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap05' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_5_{n}.cir').exists()]
IDEAL = 1e-4  # tolerancia de las netlists con amplificadores de ganancia 10⁶
# Con ganancia de lazo cerrado 400 (problema 5.17 c) la netlist se aparta del ideal en 4×10⁻⁴.
TOLERANCIA_SPICE = {17: 1e-3}


def esperado(n):
    """Las respuestas de problema_5_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_5_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_5_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_5_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_5_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_5_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_5_{n}.cir', esperado(n), rel=TOLERANCIA_SPICE.get(n, IDEAL))
