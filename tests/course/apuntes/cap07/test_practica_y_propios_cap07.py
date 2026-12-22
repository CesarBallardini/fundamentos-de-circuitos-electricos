"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 7.

Cada uno tiene su .py, su .m y, si ngspice puede calcular lo pedido, su .cir, y su caja en los apuntes; las versiones
se comparan con la respuesta del libro (problemas de práctica) o con el resultado de los apuntes (ejemplos propios).
Las netlists son análisis .tran: miden con el paso de tiempo de la simulación, con una tolerancia de 2e-3.
"""

import json
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap07'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap07-circuitos-de-primer-orden.md'
E = math.e

# Valores del ejemplo propio 7.7 (cortocircuito en una barra de 13.2 kV, 50 Hz, 10 kA, τ = 45 ms).
W_RED = 2 * math.pi * 50
X_R = W_RED * 45e-3
Z_RED = 13.2e3 / math.sqrt(3) / 10e3
R_RED = Z_RED / math.sqrt(1 + X_R**2)
IM = math.sqrt(2) * 10.0  # kA
TH = math.atan(X_R)


def i_falla(t):
    """Corriente de falla del ejemplo propio 7.7, en kA."""
    return IM * (math.sin(W_RED * t - TH) + math.sin(TH) * math.exp(-t / 45e-3))


T_PICO = 9.5936432e-3  # raíz de di/dt = 0 en el primer medio ciclo (comprobada abajo con i_falla)
V0_UNIDAD = math.sqrt(2) * 13.2 / math.sqrt(3)  # kV

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_7_1': (
        'problema de práctica 7.1',
        {'R_eq [Ω]': 12.0, 'τ [s]': 4.0, 'vx(0) [V]': 10.0, 'io(0) [A]': -2.5, 'vC(4 s) [V]': 30 / E},
        1e-9,
    ),
    'problema_de_practica_7_2': (
        'problema de práctica 7.2',
        {'v(0) [V]': 8.0, 'τ [s]': 0.5, 'wC(0) [J]': 16 / 3, 'v(1 s) [V]': 8 * E**-2},
        1e-9,
    ),
    'problema_de_practica_7_3': (
        'problema de práctica 7.3',
        {'R_eq [Ω]': 53 / 6, 'τ [s]': 1 / 53, 'vx(0) [V]': -15.0, 'i(10 ms) [A]': 5 * E**-0.53},
        1e-9,
    ),
    'problema_de_practica_7_4': (
        'problema de práctica 7.4',
        {'i(0) [A]': 2.0, 'R_Th [Ω]': 4.0, 'τ [s]': 0.5, 'i(1 s) [A]': 2 * E**-2},
        1e-9,
    ),
    'problema_de_practica_7_5': (
        'problema de práctica 7.5',
        {
            'i(0−) [A]': 4.0,
            'io(0−) [A]': 2.0,
            'vo(0−) [V]': 8.0,
            'τ [s]': 0.5,
            'io(0+) [A]': -4 / 3,
            'vo(0+) [V]': 8 / 3,
            'i(1 s) [A]': 4 * E**-2,
        },
        1e-9,
    ),
    'problema_de_practica_7_6': (
        'problema de práctica 7.6',
        {
            'i(1) [A]': 10.0,
            'i(3) [A]': -10.0,
            'i(5) [A]': 0.0,
            'q(1) [C]': 10.0,
            'q(2) [C]': 20.0,
            'q(3) [C]': 10.0,
            'q(4) [C]': 0.0,
            'q(6) [C]': 0.0,
        },
        1e-9,
    ),
    'problema_de_practica_7_7': (
        'problema de práctica 7.7',
        {'i(-1 s) [A]': 0.0, 'i(0.5 s) [A]': 1.0, 'i(2 s) [A]': -2.0, 'i(2.5 s) [A]': -1.0, 'i(4 s) [A]': 0.0},
        1e-9,
    ),
    'problema_de_practica_7_8': (
        'problema de práctica 7.8',
        {'h(-1)': 0.0, 'h(1)': 4.0, 'h(2)': 4.0, 'h(4)': 2.0, 'h(7)': 0.0, 'diferencia máxima': 0.0},
        1e-9,
    ),
    # Con un pulso gaussiano de desvío 1e-3 en lugar del impulso, las integrales difieren en unos 5e-6.
    'problema_de_practica_7_9': (
        'problema de práctica 7.9',
        {'a)': 28.0, 'b)': -1.0, 'a) con un pulso angosto': 28.0, 'b) con un pulso angosto': -1.0},
        1e-5,
    ),
    # El libro imprime v = −5 + 15e^(−2t) V y v(0.5) = 0.5182 V: errata, ver la nota del problema en los apuntes.
    'problema_de_practica_7_10': (
        'problema de práctica 7.10',
        {'v(0) [V]': 10.0, 'v(∞) [V]': 6.25, 'τ [s]': 0.5, 'v(0.5 s) [V]': 6.25 + 3.75 / E},
        1e-9,
    ),
    'problema_de_practica_7_11': (
        'problema de práctica 7.11',
        {
            'v(0−) [V]': 20.0,
            'i(0−) [A]': 0.0,
            'v(∞) [V]': 10.0,
            'τ [s]': 2 / 3,
            'i(0+) [A]': -4.0,
            'v(1 s) [V]': 10 * (1 + E**-1.5),
            'i(1 s) [A]': -2 * (1 + E**-1.5),
        },
        1e-9,
    ),
    'problema_de_practica_7_12': (
        'problema de práctica 7.12',
        {'i(0) [A]': 3.0, 'i(∞) [A]': 2.0, 'τ [s]': 0.1, 'i(0.1 s) [A]': 2 + 1 / E},
        1e-9,
    ),
    'problema_de_practica_7_13': (
        'problema de práctica 7.13',
        {
            'τ1 [s]': 1 / 9,
            'i(1 s) [A]': 2 * (1 - E**-9),
            'i(2 s) [A]': 2 * (1 - E**-18),
            'τ2 [s]': 0.2,
            'i(∞) [A]': 3.6,
            'i(3 s) [A]': 3.6 + (2 * (1 - E**-18) - 3.6) * E**-5,
        },
        1e-9,
    ),
    'problema_de_practica_7_14': (
        'problema de práctica 7.14',
        {'τ [s]': 0.5, 'vo(0+) [V]': -4.0, 'vo(0.5 s) [V]': -4 / E},
        1e-9,
    ),
    'problema_de_practica_7_15': (
        'problema de práctica 7.15',
        {'vo(∞) [mV]': -40.0, 'τ [s]': 0.1, 'v(0.1 s) [mV]': 40 * (1 - 1 / E), 'vo(0.1 s) [mV]': -40 * (1 - 1 / E)},
        1e-9,
    ),
    'problema_de_practica_7_16': (
        'problema de práctica 7.16',
        {'vo(∞) [V]': 6.0, 'τ [ms]': 20.0, 'vo(20 ms) [V]': 6 * (1 - 1 / E)},
        1e-9,
    ),
    'problema_de_practica_7_17': (
        'problema de práctica 7.17',
        {'v(∞) [V]': 8.0, 'R_Th [Ω]': 2.0, 'τ [s]': 1.0, 'v(1 s) [V]': 8 * (1 - 1 / E)},
        1e-9,
    ),
    'problema_de_practica_7_18': (
        'problema de práctica 7.18',
        {'i(∞) [A]': 6.0, 'R_Th [Ω]': 10.0, 'τ [s]': 0.2, 'i(0.2 s) [A]': 6 + 4 / E},
        1e-9,
    ),
    'problema_de_practica_7_19': (
        'problema de práctica 7.19',
        {
            'τ con R nulo [ms]': 1600 / 7,
            'i final con R nulo [µA]': 9000 / 14,
            't con R nulo [ms]': -1600 / 7 * math.log(1 - 120 * 14 / 9000),
            'τ con R de 6 kΩ [ms]': 400.0,
            'i final con R de 6 kΩ [µA]': 450.0,
            't con R de 6 kΩ [ms]': -400 * math.log(1 - 120 / 450),
        },
        1e-9,
    ),
    'problema_de_practica_7_20': (
        'problema de práctica 7.20',
        {
            'a) q [C]': 0.16,
            'b) w [J]': 6.4,
            'c) i media [A]': 200.0,
            'd) p media [kW]': 8.0,
            'e) t de recarga [s]': 32.0,
        },
        1e-9,
    ),
    'problema_de_practica_7_21': (
        'problema de práctica 7.21',
        {'i(∞) [mA]': 550.0, 'τ [ms]': 2.5, 'td [ms]': 2.5 * math.log(11 / 4)},
        1e-9,
    ),
    'problema_de_practica_7_22': (
        'problema de práctica 7.22',
        {'I [A]': 2.4, 'τ [ms]': 4.0, 't carga [ms]': 20.0, 'w [mJ]': 57.6, 'v [kV]': 24.0},
        1e-9,
    ),
    'propio_7_1': (
        'ejemplo propio 7.1',
        {
            'V0 [kV]': V0_UNIDAD,
            'R máx IEC [MΩ]': 600 / math.log(V0_UNIDAD * 1e3 / 75) / 5,
            'R máx IEEE [MΩ]': 300 / math.log(V0_UNIDAD * 1e3 / 50) / 5,
            'τ [s]': 100.0,
            't hasta 75 V [s]': 100 * math.log(V0_UNIDAD * 1e3 / 75),
            'v(60 s) [kV]': V0_UNIDAD * E**-0.6,
            'I0 [mA]': V0_UNIDAD / 20,
            'P en servicio [W]': 13.2e3**2 / 3 / 20e6,
            'W [J]': 0.5 * 5e-6 * (V0_UNIDAD * 1e3) ** 2,
        },
        1e-9,
    ),
    'propio_7_4': (
        'ejemplo propio 7.4',
        {
            'τ [s]': 0.2,
            'I máx [A]': 40.0,
            't95 [s]': 0.2 * math.log(20),
            'W del capacitor [J]': 2888.0,
            'W del resistor [J]': 3192.0,
            'W de la batería [J]': 6080.0,
        },
        1e-9,
    ),
    'propio_7_6': (
        'ejemplo propio 7.6',
        {
            'τ [ms]': 5.0,
            'i(∞) [A]': 5.0,
            'td con 110 V [ms]': 5 * math.log(2.5),
            'td con 88 V [ms]': 5 * math.log(4),
            'td con 77 V [ms]': 5 * math.log(7),
            'V mínima [V]': 66.0,
            'i(τ) con 110 V [A]': 5 * (1 - 1 / E),
        },
        1e-9,
    ),
    'propio_7_7': (
        'ejemplo propio 7.7',
        {
            'R [Ω]': R_RED,
            'L [mH]': 45e-3 * R_RED * 1e3,
            'Im [kA]': IM,
            'θ [°]': math.degrees(TH),
            'cd inicial [kA]': IM * math.sin(TH),
            'i pico [kA]': i_falla(T_PICO),
            't pico [ms]': T_PICO * 1e3,
            'κ': i_falla(T_PICO) / IM,
            'κ de la IEC 60909': 1.02 + 0.98 * math.exp(-3 / X_R),
            'cd a 50 ms [kA]': IM * math.sin(TH) * math.exp(-50 / 45),
            'i(50 ms) [kA]': i_falla(50e-3),
            'i(60 ms) [kA]': i_falla(60e-3),
            'i(100 ms) [kA]': i_falla(100e-3),
        },
        1e-6,  # el instante del pico está escrito con ocho cifras
    ),
}
# Los que no tienen netlist: ngspice no calcula lo pedido (formas de onda e integrales con funciones singulares).
SIN_CIRCUITO = {f'problema_de_practica_7_{n}' for n in (6, 7, 8, 9)}
CON_CIRCUITO = [archivo for archivo in ESPERADO if archivo not in SIN_CIRCUITO]


def test_el_pico_del_ejemplo_propio_7_7_anula_la_derivada():
    paso = 1e-9
    assert i_falla(T_PICO) >= max(i_falla(T_PICO - paso), i_falla(T_PICO + paso))


def test_cada_item_del_inventario_tiene_sus_archivos():
    inventario = json.loads((HERE / 'inventario.json').read_text(encoding='utf-8'))
    for clave, veredicto in inventario.items():
        clase, numero = clave.split(' ')
        if clase == 'ejemplo':
            continue
        prefijo = 'problema_de_practica' if clase == 'práctica' else 'propio'
        archivo = f'{prefijo}_{numero.replace(".", "_")}'
        assert archivo in ESPERADO, clave
        assert (archivo not in SIN_CIRCUITO) == bool(veredicto['spice']), clave


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_tiene_sus_archivos_y_su_caja(archivo):
    titulo = ESPERADO[archivo][0]
    for extension in ('py', 'm'):
        assert (HERE / f'{archivo}.{extension}').exists(), extension
    assert (HERE / f'{archivo}.cir').exists() == (archivo not in SIN_CIRCUITO)
    apuntes = APUNTES.read_text(encoding='utf-8')
    assert f'??? example "Código del {titulo}"' in apuntes
    for ruta in re.findall(rf'--8<-- "([^"]*/{archivo}\.\w+)"', apuntes):
        assert (RAIZ / ruta).exists(), ruta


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
    cajas.spice(HERE / f'{archivo}.cir', esperado, rel=max(rel, 2e-3))
