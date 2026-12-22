"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 4.

Cada uno tiene su .py, su .m y, si ngspice puede calcular lo pedido, su .cir, y su caja en los apuntes; las versiones
se comparan con la respuesta del libro (problemas de práctica) o con el resultado de los apuntes (ejemplos propios).
"""

import pathlib

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap04'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap04-teoremas-de-circuitos.md'

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_4_1': ('problema de práctica 4.1', {'vo con 15 A [V]': 10.0, 'vo con 30 A [V]': 20.0}, 1e-9),
    'problema_de_practica_4_2': ('problema de práctica 4.2', {'vs con Vo de 1 V [V]': 2.5, 'Vo [V]': 4.0}, 1e-9),
    'problema_de_practica_4_3': (
        'problema de práctica 4.3',
        {'vo por 8 A [V]': 8.0, 'vo por 20 V [V]': 4.0, 'vo [V]': 12.0},
        1e-9,
    ),
    'problema_de_practica_4_4': (
        'problema de práctica 4.4',
        {'vx por 10 V [V]': 2.5, 'vx por 2 A [V]': 10.0, 'vx [V]': 12.5},
        1e-9,
    ),
    'problema_de_practica_4_5': (
        'problema de práctica 4.5',
        {'I por 16 V [A]': 1.0, 'I por 12 V [A]': -0.75, 'I por 4 A [A]': 0.5, 'I [A]': 0.75},
        1e-9,
    ),
    # El libro redondea io = 1.78 A; el exacto es 105/59 A.
    'problema_de_practica_4_6': ('problema de práctica 4.6', {'Req [Ω]': 70 / 59, 'io [A]': 105 / 59}, 1e-9),
    'problema_de_practica_4_7': ('problema de práctica 4.7', {'ix [A]': 20 / 17, 'v [V]': 200 / 17}, 1e-9),
    'problema_de_practica_4_8': ('problema de práctica 4.8', {'VTh [V]': 6.0, 'RTh [Ω]': 3.0, 'I [A]': 1.5}, 1e-9),
    'problema_de_practica_4_9': (
        'problema de práctica 4.9',
        {'VTh [V]': 16 / 3, 'RTh [Ω]': 4 / 9, 'isc [A]': 12.0},
        1e-9,
    ),
    'problema_de_practica_4_10': ('problema de práctica 4.10', {'VTh [V]': 0.0, 'RTh [Ω]': -7.5}, 1e-9),
    # El libro imprime RN = 4 Ω: errata, ver la nota del problema en los apuntes.
    'problema_de_practica_4_11': (
        'problema de práctica 4.11',
        {'RN [Ω]': 3.0, 'IN [A]': 4.5, 'VTh [V]': 13.5},
        1e-9,
    ),
    'problema_de_practica_4_12': (
        'problema de práctica 4.12',
        {'VTh [V]': 10.0, 'IN [A]': 10.0, 'RN [Ω]': 1.0},
        1e-9,
    ),
    'problema_de_practica_4_13': (
        'problema de práctica 4.13',
        {'VTh [V]': 7.0, 'RTh [Ω]': 38 / 9, 'RL [Ω]': 38 / 9, 'p máx [W]': 441 / 152},
        1e-9,
    ),
    'problema_de_practica_4_14': (
        'problema de práctica 4.14',
        {'VTh [V]': 16 / 3, 'RTh [Ω]': 4 / 9, 'IN [A]': 12.0, 'GN [S]': 2.25},
        1e-9,
    ),
    'problema_de_practica_4_15': (
        'problema de práctica 4.15',
        {
            'RL de máxima potencia [kΩ]': 2.0,
            'p máx [µW]': 125.0,
            'p con 1 kΩ [µW]': 1000 / 9,
            'p con 4 kΩ [µW]': 1000 / 9,
        },
        1e-9,
    ),
    'problema_de_practica_4_16': (
        'problema de práctica 4.16',
        {'vs [V]': 9.0, 'iL con 20 Ω [A]': 0.4, 'Rs [Ω]': 2.5, 'vL con 20 Ω [V]': 8.0, 'v con 10 Ω [V]': 7.2},
        1e-9,
    ),
    'problema_de_practica_4_17': ('problema de práctica 4.17', {'Rx [kΩ]': 3.2, 'v1/v = v2/v': 16 / 21}, 1e-9),
    'problema_de_practica_4_18': (
        'problema de práctica 4.18',
        {'VTh [V]': 3.2, 'RTh [Ω]': 36.0, 'I [mA]': 64.0},
        1e-9,
    ),
    'propio_4_2': (
        'ejemplo propio 4.2',
        {
            'v1 [V]': 91.0,
            'v2 [V]': 89.0,
            'v3 [V]': 75.0,
            'i12 [A]': 2.0,
            'i13 [A]': 8.0,
            'i23 [A]': 7.0,
            'i13 por G1 [A]': 6.0,
            'i13 por G2 [A]': 2.0,
            'P línea 1-3 [W]': 128.0,
            'i13 redespachada [A]': 7.8,
        },
        1e-9,
    ),
    'propio_4_3': (
        'ejemplo propio 4.3',
        {'vB [V]': 28.0, 'vB nodal [V]': 28.0, 'vA [V]': 80 / 3, 'P de 36 V [W]': 56.0, 'P de 3 A [W]': 84.0},
        1e-9,
    ),
    'propio_4_5': (
        'ejemplo propio 4.5',
        {
            'IN [A]': 370.0,
            'RTh [Ω]': 2 / 3,
            'VTh [V]': 740 / 3,
            'Scc [kW]': 740 / 3 * 370 / 1e3,
            'V3 [V]': 231.25,
            'IL [A]': 23.125,
            'PL [kW]': 231.25**2 / 10 / 1e3,
            'v1 [V]': 240.625,
            'v2 [V]': 235.625,
            'V3 nodal [V]': 231.25,
            'RTh sin 1-3 [Ω]': 2.0,
            'VTh sin 1-3 [V]': 240.0,
            'IN sin 1-3 [A]': 120.0,
            'V3 sin 1-3 [V]': 200.0,
        },
        1e-9,
    ),
    'propio_4_7': (
        'ejemplo propio 4.7',
        {
            'VTh [V]': 20 / 3 - 210 / 31,
            'RTh [Ω]': 2000 / 3 + 2100 / 3.1,
            'I [µA]': (20 / 3 - 210 / 31) / (2000 / 3 + 2100 / 3.1 + 50) * 1e6,
            'I con 2002 Ω [µA]': (20 / 3 - 20020 / 3002) / (2000 / 3 + 2002e3 / 3002 + 50) * 1e6,
            'I con 2020 Ω [µA]': (20 / 3 - 20200 / 3020) / (2000 / 3 + 2020e3 / 3020 + 50) * 1e6,
            'I con 2200 Ω [µA]': (20 / 3 - 22000 / 3200) / (2000 / 3 + 2200e3 / 3200 + 50) * 1e6,
        },
        1e-9,
    ),
}
# Los que no tienen netlist: ngspice no calcula lo pedido (el problema de práctica 4.17 pide la resistencia que
# equilibra el puente, un cálculo inverso).
SIN_CIRCUITO = {'problema_de_practica_4_17'}
CON_CIRCUITO = [archivo for archivo in ESPERADO if archivo not in SIN_CIRCUITO]


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_tiene_sus_archivos_y_su_caja(archivo):
    titulo = ESPERADO[archivo][0]
    for extension in ('py', 'm'):
        assert (HERE / f'{archivo}.{extension}').exists(), extension
    assert (HERE / f'{archivo}.cir').exists() == (archivo not in SIN_CIRCUITO)
    assert f'??? example "Código del {titulo}"' in APUNTES.read_text(encoding='utf-8')


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_python(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.python(HERE / f'{archivo}.py', esperado, rel=rel)


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_octave(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.octave(HERE / f'{archivo}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('archivo', CON_CIRCUITO)
def test_spice(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.spice(HERE / f'{archivo}.cir', esperado, rel=max(rel, 1e-6))
