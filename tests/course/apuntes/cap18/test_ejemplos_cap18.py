"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 18 (ejemplo_18_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve (18.7 y 18.8); las tres
versiones se comparan con el resultado del libro (corregido donde hay errata). Las transformadas son expresiones y
se comparan como texto; las comprobaciones numéricas que agregan los archivos (la definición integrada con quad en
una frecuencia, los residuos, la energía por Parseval) se comparan con la fórmula del libro evaluada.
"""

import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap18'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap18-transformada-de-fourier.md'
EJEMPLOS = range(1, 13)  # el capítulo tiene los ejemplos 18.1 a 18.12

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: (
        {
            'a) transformada de δ(t − t0)': 'e^(−jωt0)',
            'a) transformada de δ(t)': '1',
            'b) transformada de e^(jω0t)': '2π δ(ω − ω0)',
            'b) transformada de 1': '2π δ(ω)',
            'c) transformada de cos ω0t': 'π δ(ω − ω0) + π δ(ω + ω0)',
            'b) área del pico con ε = 0.1': 2 * math.pi,  # el peso del impulso de 2πδ(ω − ω0)
        },
        1e-9,
    ),
    # F = 20 senc ω evaluada: F(0) = 20, F(1) = 20 sen 1, primer cero en π.
    2: (
        {
            'F(ω)': 'Aτ senc(ωτ/2) = 20 senc ω',
            'F(0)': 20.0,
            'F(1)': 20 * math.sin(1.0),
            'primer cero [rad/s]': math.pi,
        },
        1e-9,
    ),
    # 1/(a + jω) con a = 2 y ω = 1, los datos supuestos de la comprobación.
    3: (
        {
            'F(ω)': '1/(a + jω)',
            '|F(1)| con a = 2': 1 / math.sqrt(5),
            'ángulo de F(1) con a = 2 [°]': -math.degrees(math.atan(0.5)),
        },
        1e-9,
    ),
    4: (
        {
            'a) transformada de sgn(t)': '2/(jω)',
            'b) transformada de e^(−a|t|)': '2a/(a² + ω²)',
            'c) transformada de sen t/t': 'π[u(ω + 1) − u(ω − 1)]',
            'b) F(2) con a = 1': 2 / (1 + 4),
            'c) sen t/t en t = 2, por la inversa': math.sin(2.0) / 2,
        },
        1e-9,
    ),
    5: ({'F(ω)': '2(1 − cos ω)/ω²', 'F(0)': 1.0, 'F(1)': 2 * (1 - math.cos(1.0))}, 1e-9),
    6: (
        {
            'a) A (polo en s = −4)': 18.0,
            'a) B (polo en s = −2)': -8.0,
            'a) f(t)': '(18e^(−4t) − 8e^(−2t)) u(t)',
            'b) amplitud de e^(−3|t|)': 2.0,
            'b) g(t)': 'δ(t) + 2e^(−3|t|)',
        },
        1e-9,
    ),
    # vo = 0.4(e^(−0.5t) − e^(−3t))u(t), evaluada en 1 s y en su máximo, t = ln 6/2.5.
    7: (
        {
            'residuo en s = −0.5': 0.4,
            'residuo en s = −3': -0.4,
            'vo(t) [V]': '0.4(e^(−0.5t) − e^(−3t)) u(t)',
            'vo(1 s) [V]': 0.4 * (math.exp(-0.5) - math.exp(-3.0)),
            't del máximo [s]': math.log(6) / 2.5,
            'vo máx [V]': 0.4 * (6 ** (-0.2) - 6 ** (-1.2)),
        },
        1e-9,
    ),
    8: ({'Io [A]': 3.288, 'fase de io [°]': -80.54, 'io(t) [A]': '3.288 cos(2t − 80.54°)'}, 1e-4),
    # Errata del libro: da 41.67 J, multiplicando por R en lugar de dividir; con la tensión dada, 25/60 J.
    9: ({'W en el tiempo [J]': 25 / 60, 'W por Parseval [J]': 25 / 60}, 1e-9),
    # El libro trunca la energía de la banda a 0.218 J (es 0.21858 J).
    10: ({'W total [J]': 0.25, 'W en |ω| < 10 rad/s [J]': 0.218, 'porcentaje [%]': 87.4}, 3e-3),
    11: (
        {
            'banda lateral inferior [Hz]': '1170000 a 1199985',
            'banda lateral superior [Hz]': '1200015 a 1230000',
            'ancho de cada banda [Hz]': 29985.0,
        },
        1e-9,
    ),
    12: ({'razón de Nyquist [kHz]': 10.0, 'fs [kHz]': 16.0}, 1e-9),
}
# Tolerancia de ngspice: el .tran de 18.7, con paso de 10 µs, y las seis cifras que imprime .meas.
TOL_SPICE = {7: 1e-4}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_18_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    assert CON_CIRCUITO == [7, 8]
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_18_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 18.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_18_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_18_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_18_{n}.cir', esperado, rel=max(rel, TOL_SPICE.get(n, 1e-6)))
