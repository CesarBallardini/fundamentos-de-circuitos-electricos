"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 6.

Cada uno tiene su .py y su .m, y un .cir si su inventario dice que ngspice lo resuelve (todos menos los problemas de
práctica 6.1, 6.2, 6.3, 6.8 y 6.9: un capacitor o un inductor solo), y su caja en los apuntes. Las versiones se
comparan con la respuesta del libro (problemas de práctica) o con el resultado de los apuntes (ejemplos propios).
Las simulaciones integran con paso finito y los amplificadores tienen ganancia 10⁶ (10⁹ en la parte de cd del ejemplo
propio 6.7): la tolerancia de SPICE es al menos 1e-4.
"""

import json
import math
import pathlib

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap06'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap06-capacitores-e-inductores.md'
SIMULACION = 1e-4  # tolerancia de las netlists

# Problema de práctica 6.15: solución exacta de vo'' + 3vo' + 2vo = 4 cos 10t con vo(0) = 2 y vo'(0) = 0.
A_615, B_615, C1_615, C2_615 = -49 / 1313, 15 / 1313, 400 / 101, -25 / 13


def vo_615(t):
    """La solución exacta del problema de práctica 6.15 en el instante t."""
    return C1_615 * math.exp(-t) + C2_615 * math.exp(-2 * t) + A_615 * math.cos(10 * t) + B_615 * math.sin(10 * t)


# Ejemplos propios 6.1, 6.3, 6.5 y 6.7: los datos de los apuntes.
VM_BANCO = 13.2e3 * math.sqrt(2 / 3)  # V, pico de la tensión de fase de 13.2 kV
W_BANCO = 0.5 * 5e-6 * VM_BANCO**2  # J
V_FASE_33 = 33e3 / math.sqrt(3)  # V eficaces
TAU_CONTACTOR = 1.5 / 220  # s

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_6_1': ('problema de práctica 6.1', {'v [V]': 40.0, 'w [mJ]': 2.4}, 1e-9),
    'problema_de_practica_6_2': (
        'problema de práctica 6.2',
        {'i(t) [A]': r'$1\cos 2000t$', 'i máx [A]': 1.0},
        1e-9,
    ),
    # El libro redondea a 93.14 mV y 1.736 V; el esperado sale de v = Im/(ωC)·(1 − cos ωt).
    'problema_de_practica_6_3': (
        'problema de práctica 6.3',
        {
            'k [V]': 0.05 / (120 * math.pi * 1e-4),
            'v(1 ms) [mV]': 0.05 / (120 * math.pi * 1e-4) * (1 - math.cos(120 * math.pi * 1e-3)) * 1e3,
            'v(5 ms) [V]': 0.05 / (120 * math.pi * 1e-4) * (1 - math.cos(120 * math.pi * 5e-3)),
        },
        1e-9,
    ),
    'problema_de_practica_6_4': ('problema de práctica 6.4', {'v(2 ms) [mV]': 100.0, 'v(5 ms) [mV]': 400.0}, 1e-9),
    'problema_de_practica_6_5': (
        'problema de práctica 6.5',
        {'i [mA]': 1.0, 'v 10 µF [V]': 9.0, 'v 20 µF [V]': 3.0, 'w 10 µF [µJ]': 405.0, 'w 20 µF [µJ]': 90.0},
        1e-9,
    ),
    'problema_de_practica_6_6': (
        'problema de práctica 6.6',
        {'Cp1 [µF]': 120.0, 'Cs [µF]': 40.0, 'Cp2 [µF]': 60.0, 'Ceq [µF]': 40.0},
        1e-9,
    ),
    'problema_de_practica_6_7': (
        'problema de práctica 6.7',
        {'Ceq [µF]': 20.0, 'q [µC]': 1200.0, 'v1 [V]': 30.0, 'v2 [V]': 30.0, 'v3 [V]': 10.0, 'v4 [V]': 20.0},
        1e-9,
    ),
    'problema_de_practica_6_8': (
        'problema de práctica 6.8',
        {'v(t) [mV]': r'$-2\sin 100t$', 'w(t) [µJ]': r'$0.2\cos^2 100t$', 'v mín [mV]': -2.0, 'w máx [µJ]': 0.2},
        1e-9,
    ),
    # El libro imprime 320 J: errata, ver la nota del problema en los apuntes.
    'problema_de_practica_6_9': (
        'problema de práctica 6.9',
        {'i(t) [A]': '$2+5t-2.5t^2$', 'i(4 s) [A]': -18.0, 'w(4 s) [J]': 324.0},
        1e-9,
    ),
    'problema_de_practica_6_10': (
        'problema de práctica 6.10',
        {'vC [V]': 3.0, 'iL [A]': 3.0, 'wC [J]': 9.0, 'wL [J]': 1.125},
        1e-9,
    ),
    'problema_de_practica_6_11': (
        'problema de práctica 6.11',
        {'L1 [mH]': 20.0, 'L2 [mH]': 30.0, 'Leq [mH]': 25.0},
        1e-9,
    ),
    # El libro permuta las tres tensiones de c): errata, ver los apuntes.
    'problema_de_practica_6_12': (
        'problema de práctica 6.12',
        {
            'a) i2(0) [A]': 0.8,
            'b) i2(t) [A]': '$-0.4+1.2e^{-2t}$',
            'b) i(t) [A]': '$-0.4+1.8e^{-2t}$',
            'c) v1(t) [V]': '$-7.2e^{-2t}$',
            'c) v2(t) [V]': '$-28.8e^{-2t}$',
            'c) v(t) [V]': '$-36e^{-2t}$',
            'i1(0.5 s) [A]': 0.6 * math.exp(-1),  # el dato del enunciado
            'i2(0.5 s) [A]': -0.4 + 1.2 * math.exp(-1),
            'v(0.5 s) [V]': -36 * math.exp(-1),
        },
        1e-9,
    ),
    'problema_de_practica_6_13': (
        'problema de práctica 6.13',
        {'RC [s]': 0.25, 'vo(t) [mV]': '$-40t$', 'pendiente [mV/s]': -40.0, 'vo(1 s) [mV]': -40.0},
        1e-9,
    ),
    'problema_de_practica_6_14': (
        'problema de práctica 6.14',
        {'RC [ms]': 20.0, 'iC [µA]': 6.0, 'vo [mV]': -60.0},
        1e-9,
    ),
    # El libro da sólo el circuito: el esperado es la solución exacta de la ecuación (apuntes).
    'problema_de_practica_6_15': (
        'problema de práctica 6.15',
        {
            'A [V]': A_615,
            'B [V]': B_615,
            'c1 [V]': C1_615,
            'c2 [V]': C2_615,
            'vo(0.5 s) [V]': vo_615(0.5),
            'vo(1 s) [V]': vo_615(1.0),
            'vo(2 s) [V]': vo_615(2.0),
            'vo(3 s) [V]': vo_615(3.0),
        },
        1e-9,
    ),
    # La derivada numérica (20001 puntos en un ciclo) se aparta de Im en menos de 1e-7.
    'propio_6_1': (
        'ejemplo propio 6.1',
        {
            'Vm [kV]': VM_BANCO / 1e3,
            'q máx [mC]': 5e-6 * VM_BANCO * 1e3,
            'Im [A]': 100 * math.pi * 5e-6 * VM_BANCO,
            'I ef [A]': 100 * math.pi * 5e-6 * VM_BANCO / math.sqrt(2),
            'W máx [J]': W_BANCO,
            'W media [J]': W_BANCO / 2,
            'p máx [kW]': 100 * math.pi * W_BANCO / 1e3,
            'Im por derivada numérica [A]': 100 * math.pi * 5e-6 * VM_BANCO,
        },
        1e-6,
    ),
    'propio_6_3': (
        'ejemplo propio 6.3',
        {
            'normal: vA [kV]': V_FASE_33 / 2e3,
            'normal: vB [kV]': V_FASE_33 / 2e3,
            'normal: sobretensión [%]': 0.0,
            'normal: C fase [µF]': 10.0,
            'una fuera: vA [kV]': V_FASE_33 * 20 / 35 / 1e3,
            'una fuera: vB [kV]': V_FASE_33 * 15 / 35 / 1e3,
            'una fuera: sobretensión [%]': 100 / 7,
            'una fuera: C fase [µF]': 15 * 20 / 35,
            'dos fuera: vA [kV]': V_FASE_33 * 20 / 30 / 1e3,
            'dos fuera: vB [kV]': V_FASE_33 * 10 / 30 / 1e3,
            'dos fuera: sobretensión [%]': 100 / 3,
            'dos fuera: C fase [µF]': 20 / 3,
            '12 por grupo: factor': 24 / 23,
        },
        1e-9,
    ),
    # La energía disipada se integra numéricamente: 1e-6.
    'propio_6_5': (
        'ejemplo propio 6.5',
        {
            'a) I0 [A]': 0.5,
            'a) W0 [J]': 0.1875,
            'b) di/dt [A/s]': 110 / 1.5,
            'b) τ [ms]': TAU_CONTACTOR * 1e3,
            'b) i(5 ms) [A]': 0.5 * (1 - math.exp(-5e-3 / TAU_CONTACTOR)),
            'b) rampa en 5 ms [A]': 110 / 1.5 * 5e-3,
            'c) vL [kV]': 15.0,
            'c) vL con 1 ms [V]': 750.0,
            'verificación: energía disipada [J]': 0.1875,
        },
        1e-6,
    ),
    'propio_6_7': (
        'ejemplo propio 6.7',
        {
            'a) v bobina pico [V]': 1e-6 * 100 * math.pi * 1e3 * math.sqrt(2),
            'a) escala [V/kA]': 0.25,
            'a) vo pico nominal [V]': 0.25e-3 * 1e3 * math.sqrt(2),
            'a) vo pico en falla [V]': 10.0,
            'b) pendiente [V/s]': 0.25,
            'b) t hasta 12 V [s]': 48.0,
            'c) vo en cd [V]': 0.251,
            'c) ωRfC': 100 * math.pi,
        },
        1e-9,
    ),
}


def test_cada_item_del_inventario_tiene_sus_archivos():
    inventario = json.loads((HERE / 'inventario.json').read_text(encoding='utf-8'))
    for clave, v in inventario.items():
        clase, numero = clave.split(' ')
        if clase == 'ejemplo':
            continue
        archivo = ('problema_de_practica_' if clase == 'práctica' else 'propio_') + numero.replace('.', '_')
        assert archivo in ESPERADO, clave
        assert (HERE / f'{archivo}.cir').exists() == v['spice'], clave


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_tiene_sus_archivos_y_su_caja(archivo):
    titulo = ESPERADO[archivo][0]
    for extension in ('py', 'm'):
        assert (HERE / f'{archivo}.{extension}').exists(), extension
    assert APUNTES.read_text(encoding='utf-8').count(f'??? example "Código del {titulo}"') == 1


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_python(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.python(HERE / f'{archivo}.py', esperado, rel=rel)


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_octave(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.octave(HERE / f'{archivo}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('archivo', [a for a in ESPERADO if (HERE / f'{a}.cir').exists()])
def test_spice(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.spice(HERE / f'{archivo}.cir', esperado, rel=max(rel, SIMULACION))
