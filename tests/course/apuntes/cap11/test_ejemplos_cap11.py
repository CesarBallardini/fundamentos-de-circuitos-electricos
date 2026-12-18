"""Pruebas de los archivos sueltos de los ejemplos del libro del capítulo 11 (ejemplo_11_N.{py,m,cir}).

Cada ejemplo tiene su .py y su .m, y un .cir si tiene un circuito que ngspice resuelve (un .ac de una sola
frecuencia); las tres versiones se comparan con el resultado del libro, con la tolerancia que admite su redondeo
(corregido donde hay errata).
"""

import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap11'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap11-analisis-de-potencia-de-ca.md'
EJEMPLOS = range(1, 19)  # el capítulo tiene los ejemplos 11.1 a 11.18

# Resultado del libro de cada ejemplo, con la tolerancia relativa que admite su redondeo.
LIBRO = {
    # El libro redondea 600 cos 55° = 344.15 a 344.2 W.
    1: ({'P [W]': 344.2, 'p(t) amplitud [W]': 600.0, 'p(t) frecuencia [rad/s]': 754.0, 'p(t) fase [°]': 35.0}, 2e-4),
    2: ({'|I| [A]': 1.576, '∠I [°]': 66.8, 'P [W]': 37.24}, 1e-3),
    3: ({'|I| [A]': 1.118, '∠I [°]': 56.57, 'P fuente, entregada [W]': 2.5, 'P 4 Ω [W]': 2.5}, 1e-3),
    4: (
        {
            'P1 fuente de corriente [W]': -367.8,
            'P2 20 Ω [W]': 160.0,
            'P3 inductor [W]': 0.0,
            'P4 capacitor [W]': 0.0,
            'P5 fuente de tensión [W]': 207.8,
        },
        1e-3,
    ),
    5: (
        {'ZTh [Ω]': 2.933 + 4.467j, 'VTh [V]': 7.333 - 1.333j, 'ZL [Ω]': 2.933 - 4.467j, 'Pmáx [W]': 2.368},
        5e-4,
    ),
    # El libro calcula P con |I| redondeado a 1.8 A: 39.29 W en lugar de 39.31 W.
    6: ({'ZTh [Ω]': 9.412 + 22.35j, 'RL [Ω]': 24.25, 'P [W]': 39.29}, 1e-3),
    7: ({'Irms [A]': 8.165, 'P 2 Ω [W]': 133.3}, 1e-3),
    8: ({'Vrms [V]': 5.0, 'P 10 Ω [W]': 2.5}, 1e-9),
    9: ({'|S| [VA]': 240.0, 'fp': 0.866, 'fp es': 'adelantado', 'R [Ω]': 25.98, 'C [µF]': 212.2}, 1e-3),
    # El libro redondea |Z| = 6.986 Ω a 7 Ω y obtiene 4.286 A y 125 W; con |Z| sin redondear, 4.294 A y 125.4 W.
    10: ({'fp': 0.9734, 'fp es': 'adelantado', 'Irms [A]': 4.294, 'P [W]': 125.4}, 1e-3),
    11: (
        {
            'S [VA]': 22.5 - 38.97j,
            '|S| [VA]': 45.0,
            'P [W]': 22.5,
            'Q [VAR]': -38.97,
            'fp': 0.5,
            'fp es': 'adelantado',
            'Z [Ω]': 20 - 34.64j,  # 40∠−60° Ω
        },
        2e-4,
    ),
    # Errata del libro: escribe la potencia reactiva como «O = … = 6.204 kVA»; es Q = 6.204 kVAR.
    12: ({'P [kW]': 10.272, 'Q [kVAR]': 6.204, 'I pico [A]': 141.4, 'Z [Ω]': 1.0272 + 0.6204j}, 2e-4),
    13: (
        {
            '|I| [A]': 10.67,
            'S línea [VA]': 455.4 + 227.7j,
            'S carga [VA]': 1708 - 1139j,
            'S fuente [VA]': 2163.5 - 910.8j,
        },
        1e-3,
    ),
    # Errata del libro en la comprobación (It = 4 − j0.435 A en lugar de 3.989 − j0.435 A); el total es el primero.
    14: (
        {
            'S1 [VA]': 207.85 - 120j,
            'S2 [VA]': 254.6 + 254.6j,
            'S total [VA]': 462.4 + 134.6j,
            '|S| [VA]': 481.6,
            'fp': 0.960,
            'fp es': 'atrasado',
        },
        2e-4,
    ),
    # El libro redondea los ángulos (36.87° y 18.19°): Q2 = 1314.4 VAR y C = 310.5 µF en lugar de 1314.7 y 310.4.
    15: ({'Q1 [VAR]': 3000.0, 'Q2 [VAR]': 1314.4, 'Qc [VAR]': 1685.6, 'C [µF]': 310.5}, 5e-4),
    # Errata del libro: imprime S = 423.7 − j324.6 VA; es 432.7 − j324.5 VA (la lectura, 432.7 W, ya es la correcta).
    16: ({'S carga [VA]': 432.7 - 324.5j, 'P wattímetro [W]': 432.7}, 2e-4),
    17: ({'cargo por demanda [USD]': 8000.0, 'cargo por energía [USD]': 11500.0, 'costo [USD]': 19500.0}, 1e-9),
    18: ({'W [kWh]': 156000.0, 'multa [kWh]': 780.0, 'costo [USD]': 9406.80}, 1e-9),
}
CON_CIRCUITO = [n for n in LIBRO if (HERE / f'ejemplo_11_{n}.cir').exists()]


def test_cada_ejemplo_tiene_sus_archivos_y_su_caja():
    assert set(LIBRO) == set(EJEMPLOS)
    apuntes = APUNTES.read_text(encoding='utf-8')
    for n in EJEMPLOS:
        for extension in ('py', 'm'):
            assert (HERE / f'ejemplo_11_{n}.{extension}').exists(), (n, extension)
        assert f'??? example "Código del ejemplo 11.{n}"' in apuntes, n
    # Cada snippet de los apuntes apunta a un archivo que existe.
    for ruta in re.findall(r'--8<-- "([^"]+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


@pytest.mark.parametrize('n', list(LIBRO))
def test_python(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.python(HERE / f'ejemplo_11_{n}.py', esperado, rel=rel)


@pytest.mark.parametrize('n', list(LIBRO))
def test_octave(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.octave(HERE / f'ejemplo_11_{n}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    esperado, rel = LIBRO[n]
    cajas.spice(HERE / f'ejemplo_11_{n}.cir', esperado, rel=max(rel, 1e-6))
