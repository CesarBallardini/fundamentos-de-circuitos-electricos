"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 2 (ejemplo_2_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve; las tres versiones se
comparan con el resultado del libro (corregido donde hay errata). Los ejemplos que también muestra la página de
ejercicios resueltos (2.6, 2.7, 2.8, 2.12, 2.13, 2.15) imprimen además la suma de las potencias absorbidas, que es
cero, y los de reducciones (2.12, 2.13, 2.15) el resultado de la reducción del libro, que coincide con el sistema.
"""

import pathlib
import re

import ejemplo_2_12
import ejemplo_2_13
import ejemplo_2_15
import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap02'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap02-leyes-basicas.md'
EJEMPLOS = range(1, 18)  # el capítulo tiene los ejemplos 2.1 a 2.17

# --- Ejemplos con la forma de las cajas: resolver() y main() que imprime «nombre = valor unidad» ---

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    1: ({'R [Ω]': 60.0}, 1e-9),
    2: ({'i [mA]': 6.0, 'G [mS]': 0.2, 'p [mW]': 180.0}, 1e-9),
    3: ({'i pico [mA]': 4.0, 'p máx [mW]': 80.0, 'p media [mW]': 40.0}, 1e-4),  # el .tran de ngspice, con paso 1 ms
    4: ({'ramas': 4, 'nodos': 3, 'lazos independientes': 2}, 1e-9),
    5: ({'i [A]': 4.0, 'v1 [V]': 8.0, 'v2 [V]': -12.0}, 1e-9),
    6: ({'i [A]': -8.0, 'vo [V]': 48.0, 'suma de potencias absorbidas [W]': 0.0}, 1e-9),
    7: ({'io [A]': 6.0, 'vo [V]': 24.0, 'suma de potencias absorbidas [W]': 0.0}, 1e-9),
    # Errata del libro: imprime v2 = 6 A y v3 = 6 A; son tensiones.
    8: (
        {
            'i1 [A]': 3.0,
            'i2 [A]': 2.0,
            'i3 [A]': 1.0,
            'v1 [V]': 24.0,
            'v2 [V]': 6.0,
            'v3 [V]': 6.0,
            'suma de potencias absorbidas [W]': 0.0,
        },
        1e-9,
    ),
    9: ({'R_eq [Ω]': 14.4}, 1e-9),
    10: ({'R_ab [Ω]': 11.2}, 1e-9),
    11: ({'G_eq [S]': 10.0, 'R_eq [Ω]': 0.1}, 1e-9),
    12: (
        {
            'vo [V]': 4.0,
            'io [A]': 4 / 3,
            'p3 [W]': 5.333,
            'vo por reducción [V]': 4.0,
            'io por reducción [A]': 4 / 3,
            'suma de potencias absorbidas [W]': 0.0,
        },
        1e-4,  # el libro redondea p3 a 5.333 W
    ),
    13: (
        {
            'vo [V]': 180.0,
            'i1 [mA]': 20.0,
            'i2 [mA]': 10.0,
            'i1 por divisor [mA]': 20.0,
            'i2 por divisor [mA]': 10.0,
            'p fuente [W]': 5.4,
            'p9k [W]': 3.6,
            'p6k [W]': 0.6,
            'p12k [W]': 1.2,
            'suma de potencias absorbidas [W]': 0.0,
        },
        1e-9,
    ),
    14: ({'R1 [Ω]': 5.0, 'R2 [Ω]': 7.5, 'R3 [Ω]': 3.0}, 1e-9),
    15: (
        {
            'R_ab [Ω]': 9.632,
            'i [A]': 12.458,
            'R_ab por estrella-delta [Ω]': 9.632,
            'suma de potencias absorbidas [W]': 0.0,
        },
        1e-4,  # el libro redondea: 9.632 Ω y 12.458 A
    ),
    # Errata del libro: imprime R2 = 1.945 Ω y R3 = 1.297 Ω, calculados con 2.777 A en lugar de 25/9 A.
    16: (
        {'I [A]': 5.0, 'I1 [A]': 2.222, 'I2 [A]': 2.778, 'R1 [Ω]': 4.05, 'R2 [Ω]': 1.944, 'R3 [Ω]': 1.296},
        2e-4,
    ),
    17: ({'R1 [kΩ]': 8.0, 'R2 [kΩ]': 48.0, 'R3 [kΩ]': 498.0, 'R4 [kΩ]': 998.0, 'sensibilidad [kΩ/V]': 10.0}, 1e-9),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_2_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_2_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 2.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_2_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_2_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_2_{n}.cir', esperado, rel=max(rel, 1e-6))


# --- Reducciones del libro: dan lo mismo que el sistema completo, no sólo con el redondeo del libro ---

REDUCCIONES = [
    (ejemplo_2_12, 'vo [V]', 'vo por reducción [V]'),
    (ejemplo_2_12, 'io [A]', 'io por reducción [A]'),
    (ejemplo_2_13, 'i1 [mA]', 'i1 por divisor [mA]'),
    (ejemplo_2_13, 'i2 [mA]', 'i2 por divisor [mA]'),
    (ejemplo_2_15, 'R_ab [Ω]', 'R_ab por estrella-delta [Ω]'),
]


@pytest.mark.parametrize('modulo, sistema, reduccion', REDUCCIONES, ids=lambda x: getattr(x, '__name__', x))
def test_reduccion_coincide_con_el_sistema(modulo, sistema, reduccion):
    resultado = modulo.resolver()
    assert resultado[reduccion] == pytest.approx(resultado[sistema], rel=1e-12)
