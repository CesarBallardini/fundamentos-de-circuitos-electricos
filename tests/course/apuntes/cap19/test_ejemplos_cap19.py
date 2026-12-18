"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 19 (ejemplo_19_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve; las tres versiones se
comparan con el resultado del libro (corregido donde hay errata: los z de 19.16 y la Vo de 19.17). El 19.11 da
fórmulas: se evalúan con datos supuestos y se comparan con el análisis nodal del circuito.
"""

import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap19'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap19-redes-de-dos-puertos.md'
EJEMPLOS = range(1, 19)  # el capítulo tiene los ejemplos 19.1 a 19.18

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'z11 [Ω]': 60.0, 'z12 [Ω]': 40.0, 'z21 [Ω]': 40.0, 'z22 [Ω]': 70.0}, 1e-9),
    2: ({'I1 [A]': 2.0, 'I2 [A]': -1j}, 1e-9),
    3: ({'y11 [S]': 0.75, 'y12 [S]': -0.5, 'y21 [S]': -0.5, 'y22 [S]': 0.625}, 1e-9),
    4: ({'y11 [S]': 0.15, 'y12 [S]': -0.05, 'y21 [S]': -0.25, 'y22 [S]': 0.25}, 1e-9),
    5: ({'h11 [Ω]': 4.0, 'h12': 2 / 3, 'h21': -2 / 3, 'h22 [S]': 1 / 9}, 1e-9),
    6: ({'ZTh [Ω]': 51.46, 'VTh [V]': -29.69}, 1e-4),
    7: (
        {
            'g11(s) [S]': r'$\frac{1}{s + 1}$',
            'g12(s)': r'$\frac{-1}{s + 1}$',
            'g21(s)': r'$\frac{1}{s + 1}$',
            'g22(s) [Ω]': r'$\frac{s^{2} + s + 1}{s^{2} + s}$',  # s(s + 1) = s² + s
        },
        1e-9,
    ),
    8: ({'A': 1.765, 'B [Ω]': 15.29, 'C [S]': 0.0588, 'D': 1.176}, 5e-4),
    9: ({'RL = ZTh [Ω]': 8.0, 'VTh [V]': 10.0, 'Pmáx [W]': 3.125}, 1e-9),
    10: (
        {
            'z11 [Ω]': 5.0,
            'z12 [Ω]': 18.5,
            'z21 [Ω]': 0.5,
            'z22 [Ω]': 2.0,
            'g11 [S]': 0.2,
            'g12': -3.7,
            'g21': 0.1,
            'g22 [Ω]': 0.15,
        },
        1e-9,
    ),
    # El libro da fórmulas: y11 = y12 = 0, y21 = −(R1 + R2)/(R1·R3), y22 = 1/R3; con R1, R2, R3 = 1, 2, 3 kΩ.
    11: (
        {
            'y11 [S]': 0.0,
            'y12 [S]': 0.0,
            'y21 [S]': -1e-3,
            'y22 [S]': 1 / 3e3,
            'y21 por la fórmula [S]': -1e-3,
            'y22 por la fórmula [S]': 1 / 3e3,
        },
        1e-9,
    ),
    12: ({'z11 [Ω]': 22.0, 'z12 [Ω]': 18.0, 'z21 [Ω]': 18.0, 'z22 [Ω]': 30.0, 'V2/Vs': 0.3509}, 1e-4),
    13: ({'y11 [S]': 6 + 2j, 'y12 [S]': -4 - 4j, 'y21 [S]': -4 - 4j, 'y22 [S]': 7 - 2j}, 1e-9),
    14: ({'A': 27.0, 'B [Ω]': 206.0, 'C [S]': 5.5, 'D': 42.0}, 1e-9),
    15: ({'h11 [Ω]': 10.0, 'h12': 0.8333, 'h21': -0.5, 'h22 [S]': 0.1833}, 2e-4),
    # Errata del libro: imprime los cuatro z con el ángulo desplazado unos 180° (fuente de 1 A al revés y 151.9 kHz).
    16: (
        {
            'z11 módulo [Ω]': 19.69,
            'z11 ángulo [°]': -4.46,
            'z12 módulo [Ω]': 19.69,
            'z12 ángulo [°]': -4.52,
            'z21 módulo [Ω]': 19.79,
            'z21 ángulo [°]': -10.23,
            'z22 módulo [Ω]': 19.54,
            'z22 ángulo [°]': -4.50,
        },
        1e-3,  # el libro redondea a cuatro cifras
    ),
    # Errata del libro: imprime Vo = −105.09 mV; es −32.82 por 3.2 mV.
    17: (
        {
            'Av': -59.46,
            'Ai': 48.83,
            'Zent [Ω]': 985.4,
            'Zsal [kΩ]': 76.6,
            'Vo/Vs': -32.82,
            'Vo [mV]': -105.02,
        },
        1e-4,
    ),
    18: ({'L3 [H]': 0.5, 'C2 [F]': 1.333, 'L1 [H]': 1.5}, 3e-4),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_19_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_19_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 19.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_19_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_19_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_19_{n}.cir', esperado, rel=max(rel, 1e-6))
