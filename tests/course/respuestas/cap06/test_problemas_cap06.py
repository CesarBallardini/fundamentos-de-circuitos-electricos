"""Pruebas de los archivos sueltos de los problemas del capítulo 6 (problemas/problema_6_N.{py,m,cir}).

problema_6_N() de soluciones_cap06.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo que
imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números. Cada problema tiene su .py y
su .m; el .cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas. Los .cir de un .tran
integran con paso finito y sus mediciones salen con seis cifras: llevan la tolerancia de SPICE_TRAN.
"""

import pathlib

import pytest
import soluciones_cap06 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap06' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_6_{n}.cir').exists()]
SPICE_TRAN = 1e-5


def esperado(n):
    """Las respuestas de problema_6_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_6_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_6_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_6_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_6_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_6_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    ruta = CARPETA / f'problema_6_{n}.cir'
    transitorio = '.tran' in ruta.read_text(encoding='utf-8').lower()
    cajas.spice(ruta, esperado(n), rel=SPICE_TRAN if transitorio else 1e-6)
