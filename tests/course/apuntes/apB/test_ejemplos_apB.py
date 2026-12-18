"""Pruebas de los archivos sueltos de los ejemplos del libro del apéndice B (ejemplo_B_N.{py,m}).

Cada ejemplo tiene su .py y su .m; ninguno tiene circuito, así que no hay .cir. Las dos versiones se comparan con el
resultado del libro, con la tolerancia que admite su redondeo. Los complejos se imprimen como dos números (parte
real e imaginaria, o módulo y ángulo en grados), porque printf de Octave imprime sólo la parte real.
"""

import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'apB'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'apB-numeros-complejos.md'
EJEMPLOS = range(1, 6)  # el apéndice tiene los ejemplos B.1 a B.5

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: (
        {
            'a) r1': 10.0,
            'a) θ1 [°]': 53.13,
            'b) r2': 10.0,
            'b) θ2 [°]': 306.87,
            'c) r3': 10.0,
            'c) θ3 [°]': 126.87,
            'd) r4': 10.0,
            'd) θ4 [°]': 233.13,
        },
        1e-5,  # ángulos con dos decimales
    ),
    2: (
        {
            'a) parte real': 6.0,
            'a) parte imaginaria': -10.39,
            'b) parte real': -12.94,
            'b) parte imaginaria': 48.3,
            'c) parte real': 7.878,
            'c) parte imaginaria': 1.389,
            'd) parte real': 10.0,
            'd) parte imaginaria': -17.32,
        },
        3e-4,  # cuatro cifras: 10.39 por 10.3923
    ),
    3: (
        {'a) parte real': 7.0, 'a) parte imaginaria': -32.0, 'b) parte real': -0.184, 'b) parte imaginaria': -0.512},
        1e-9,
    ),
    # El libro imprime 9.672 porque arrastra el denominador redondeado; con más cifras es 9.6711 (no es errata).
    4: (
        {'a) módulo': 9.672, 'a) ángulo [°]': 40.66, 'b) parte real': 0.1622, 'b) parte imaginaria': -0.027},
        1.1e-3,  # el libro da −0.027 por −0.027027
    ),
    # El libro imprime 26.56°; el ángulo exacto es 26.5651°, y 53.13°/2 = 26.565° admite los dos redondeos.
    5: (
        {
            'a) módulo de la raíz': 3.162,
            'a) ángulo de la raíz [°]': 26.56,
            'b) módulo de A^4': 1e4,
            'b) ángulo de A^4 [°]': 212.52,
        },
        3e-4,
    ),
}


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_B_{n}.{extension}').exists(), (n, extension)
        assert not (HERE / f'ejemplo_B_{n}.cir').exists(), n  # sin circuito: sin pestaña SPICE
        assert f'??? example "Código del ejemplo B.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_B_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_B_{n}.m', esperado, rel=max(rel, 1e-5))
