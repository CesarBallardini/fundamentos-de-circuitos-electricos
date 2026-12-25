"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 14.

Cada uno tiene su .py y su .m, su .cir si tiene circuito, y su caja en los apuntes; las versiones se comparan con la
respuesta del libro (problemas de práctica) o con el resultado de los apuntes (ejemplos propios y los valores que el
libro no da, marcados «apuntes»), con una tolerancia de 1e-3 porque el libro da tres o cuatro cifras. Donde el libro
tiene una errata o redondea más que eso, el valor esperado es el recalculado de los apuntes, con un comentario. Los
problemas de práctica 14.3 a 14.6 parten de una función de transferencia o de un diagrama de Bode: no tienen netlist.
"""

import json
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap14'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap14-respuestas-en-frecuencia.md'
REL = 1e-3

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_14_1': (
        'problema de práctica 14.1',
        {
            'H en ω0': 0.707,
            'φ en ω0 [°]': 45,
            'H en 10ω0': 0.99504,  # apuntes
            'φ en 10ω0 [°]': 5.7106,  # apuntes
        },
        REL,
    ),
    'problema_de_practica_14_2': (
        'problema de práctica 14.2',
        {
            'numerador': [5, 17.5, 15],
            'denominador': [1, 4, 5],
            'ceros': [-1.5, -2],
            'polos': [complex(-2, 1), complex(-2, -1)],
            'Vo/Ii en 1 rad/s, módulo [Ω]': 3.563,  # apuntes
            'Vo/Ii en 1 rad/s, fase [°]': 15.255,  # apuntes
        },
        REL,
    ),
    'problema_de_practica_14_3': (
        'problema de práctica 14.3',  # el libro da sólo los diagramas; los valores, de los apuntes
        {
            'K': 1,
            'esquinas [rad/s]': [2, 10],
            'pendientes de la asíntota [dB/década]': [-20, 0.0, -20],
            'fase en ω → 0 y en ω → ∞ [°]': [-90, -90],
            'HdB exacta en ω = 1 [dB]': 0.92589,
        },
        REL,
    ),
    'problema_de_practica_14_4': (
        'problema de práctica 14.4',  # el libro da sólo los diagramas; los valores, de los apuntes
        {
            'K': 0.125,
            'esquinas [rad/s]': [4, 10],
            'pendientes de la asíntota [dB/década]': [20, 0.0, -40],
            'fase en ω → 0 y en ω → ∞ [°]': [90, -180],
            'HdB de la asíntota en ω = 4 [dB]': -6.0206,
            'HdB exacta en ω = 4 [dB]': -10.32,
        },
        REL,
    ),
    'problema_de_practica_14_5': (
        'problema de práctica 14.5',  # el libro da sólo los diagramas y −32 dB en ω = 1; los valores, de los apuntes
        {
            'K': 0.025,
            'ωn [rad/s]': 20,
            'ζ': 2,
            'polos del factor cuadrático': [-5.359, -74.641],
            'pendientes de la asíntota [dB/década]': [-20, -60],
            'fase en ω → 0 y en ω → ∞ [°]': [-90, -270],
            'HdB de la asíntota en ω = 1 [dB]': -32.041,
            'HdB exacta en ω = 1 [dB]': -32.191,
        },
        REL,
    ),
    'problema_de_practica_14_6': (
        'problema de práctica 14.6',  # el libro da 200(s + 0.5)/((s + 1)(s + 10)²); el resto, de los apuntes
        {
            'K': 1,
            'cero [rad/s]': 0.5,
            'polos [rad/s]': [1, 10, 10],
            'coeficiente del numerador': 200,
            'nivel de la meseta [dB]': 6.0206,
            'HdB exacta en ω = 3 [dB]': 4.9335,
        },
        REL,
    ),
    'problema_de_practica_14_7': (
        'problema de práctica 14.7',
        {
            'C [µF]': 0.625,
            'ω1 [rad/s]': 7920,
            'ω2 [rad/s]': 8080,
            'B [rad/s]': 160,
            'P en ω0 [kW]': 1.25,
            'P en ω1 y ω2 [kW]': 0.625,
        },
        REL,
    ),
    'problema_de_practica_14_8': (
        'problema de práctica 14.8',
        {
            'ω0 [krad/s]': 100,
            'ω1 [krad/s]': 99,  # el libro usa ω0 − B/2; el exacto es 99.005
            'ω2 [krad/s]': 101,  # el libro usa ω0 + B/2; el exacto es 101.005
            'Q': 50,
            'B [krad/s]': 2,
        },
        REL,
    ),
    'problema_de_practica_14_9': (
        'problema de práctica 14.9',
        {
            'ω0 [rad/s]': 2.179,
            'Z en ω0 [Ω]': 0.5,  # apuntes
        },
        REL,
    ),
    'problema_de_practica_14_10': (
        'problema de práctica 14.10',
        {
            'H(0)': 0.0,
            'H(∞)': 0.5,
            'ωc [krad/s]': 25,
        },
        REL,
    ),
    'problema_de_practica_14_11': (
        'problema de práctica 14.11',
        {
            'L [H]': 15.92,
            'C [pF]': 3.9,
            'Q': 101,
            'f1 con L y C [kHz]': 20.1,
            'f2 con L y C [kHz]': 20.3,
        },
        REL,
    ),
    'problema_de_practica_14_12': (
        'problema de práctica 14.12',
        {
            'Ri [Ω]': 795.77,  # el libro redondea a 800 Ω
            'Rf [kΩ]': 3.9789,  # el libro redondea a 4 kΩ
            '|H| en 1 MHz': 5,
            'fc [kHz]': 2,
        },
        REL,
    ),
    'problema_de_practica_14_13': (
        'problema de práctica 14.13',
        {
            'ω1 [krad/s]': 19.025,
            'ω2 [krad/s]': 21.025,
            'C1 [nF]': 5.2562,  # el libro: 4.762 nF, con C1 y C2 intercambiados (errata) y ω0 ∓ B/2
            'C2 [nF]': 4.7562,  # el libro: 5.263 nF (errata)
            'Rf [kΩ]': 50,
            '|H| en 1 Hz': 5,
            '|H| en ω0': 4.7503,
            '|H| en ω0 con los capacitores del libro': 5.2499,
        },
        REL,
    ),
    'problema_de_practica_14_14': (
        'problema de práctica 14.14',
        {
            'Km': 1061,
            'Kf': 62832,
            "R' [kΩ]": 1.061,  # el libro escribe «1 061 kΩ» (errata)
            "L' [mH]": 33.77,
            '|H| en 10 kHz': 0.35355,
            '|H| en 20 kHz': 0.062017,
        },
        REL,
    ),
    'problema_de_practica_14_15': (
        'problema de práctica 14.15',  # el libro da sólo las curvas; los valores, de los apuntes
        {
            'H(0)': 0.25,
            'H(∞)': 1,
            'fz [Hz]': 26.526,
            'fp [Hz]': 106.1,
            'f de la fase máxima [Hz]': 53.052,
            'fase máxima [°]': 36.87,
            '|H| en 1 Hz': 0.25017,
            '|H| en 1 kHz': 0.99477,
            'fase en 1 kHz [°]': 4.5371,
        },
        REL,
    ),
    'problema_de_practica_14_16': (
        'problema de práctica 14.16',  # el libro da sólo las curvas; los valores, de los apuntes
        {
            'f0 [kHz]': 7.9577,
            'Vo en f0 [dB]': 60,
            'Q': 50,
            'B [Hz]': 159.15,
            'Vo en 1 kHz [dB]': 8.143,
            'fase en 1 kHz [°]': 89.854,
            'Vo en 100 kHz [dB]': 4.0916,
            'fase en 100 kHz [°]': -89.908,
        },
        REL,
    ),
    'problema_de_practica_14_17': (
        'problema de práctica 14.17',
        {
            'C en 108 MHz [pF]': 0.543,
            'C en 88 MHz [pF]': 0.818,
            'f0 con la C menor [MHz]': 108,
            'f0 con la C mayor [MHz]': 88,
        },
        REL,
    ),
    'problema_de_practica_14_18': (
        'problema de práctica 14.18',
        {
            'B [rad/s]': 1683.9,
            'L [H]': 0.3563,  # el libro: 0.356 H
            'C [nF]': 39.83,
            'f0 con L y C [Hz]': 1336,
            'f1 con L y C [Hz]': 1208.7,
            'f2 con L y C [Hz]': 1476.7,
        },
        REL,
    ),
    'problema_de_practica_14_19': (
        'problema de práctica 14.19',
        {
            'L [mH]': 0.64,
            'fc [kHz]': 1.989,
            'fc del pasabajas [kHz]': 1.9894,
        },
        REL,
    ),
    'propio_14_1': (
        'ejemplo propio 14.1',  # resultados de los apuntes
        {
            'f de −3.01 dB [Hz]': 400,
            'H en 1200 Hz [dB]': -19.138,
            'asíntota en 1200 Hz [dB]': -19.085,
            'H en 2350 Hz [dB]': -30.764,
            'primer orden en 2350 Hz [dB]': -15.504,
            'ganancia en 50 Hz': 0.99988,
            'fase en 50 Hz [°]': -10.181,
            'fase en 49.5 Hz [°]': -10.078,
            'fase en 50.5 Hz [°]': -10.284,
            'L [mH]': 158.31,
            'R [Ω]': 562.7,
        },
        REL,
    ),
    'propio_14_2': (
        'ejemplo propio 14.2',  # resultados de los apuntes
        {
            'Zred en 50 Hz [Ω]': complex(3.7406, 18.662),
            'Scc [MVA]': 933.67,
            'QC [Mvar]': 17.424,
            'h estimado': 7.3202,
            'h del pico sin la carga': 7.3214,
            '|Z22| en el pico sin la carga [Ω]': 4988.2,
            'h del pico con la carga': 8.2815,
            '|Z22| en el pico con la carga [Ω]': 1166.1,
            'h de la fase nula con la carga': 8.2398,
            'Ibanco/Iinyectada': 9.6569,
            '|Z22| en h = 5 con el banco [Ω]': 121.23,
            '|Z22| en h = 5 sin el banco [Ω]': 75.994,
        },
        REL,
    ),
    'propio_14_3': (
        'ejemplo propio 14.3',  # resultados de los apuntes
        {
            'XC [Ω]': 1047.4,
            'XL [Ω]': 47.416,
            'R [Ω]': 5.5714,
            'C [µF]': 3.039,
            'L [mH]': 150.93,
            'ft [Hz]': 235,
            'B [Hz]': 5.875,
            'h de media potencia, la menor': 4.6416,
            'h de media potencia, la mayor': 4.7591,
            'tensión de los capacitores / tensión de la barra': 1.0474,
            '|Zf| en h = 5 [Ω]': 28.153,
            'fase de Zf en h = 5 [°]': 78.586,
            'h del mínimo': 4.7043,
            '|Z22| en el mínimo [Ω]': 5.4745,
            'h del pico': 4.0596,
            '|Z22| en el pico [Ω]': 251.22,
            'h del pico estimado': 3.9814,
            '|Z22| en h = 5 [Ω]': 20.547,
            '|Z22| en h = 7 [Ω]': 66.094,
            'V2 de quinta armónica [V]': 513.69,
            'V2 de quinta armónica [%]': 0.48338,
            'V2 de quinta con el banco [%]': 2.8518,
            'V2 de quinta sin compensación [%]': 1.7877,
            'corriente del filtro en la quinta [A]': 18.246,
            'h de sintonía con C un 5 % menor': 4.8221,
            'h del pico con la sintonía en 5': 4.2513,
            'corriente máxima del filtro por ampere [A]': 3.9174,
            'f de la corriente máxima [Hz]': 204.45,
        },
        REL,
    ),
    'propio_14_4': (
        'ejemplo propio 14.4',  # resultados de los apuntes
        {
            "a) 60 Hz: R' [Ω]": 5.5714,
            "a) 60 Hz: L' [mH]": 125.77,
            "a) 60 Hz: C' [µF]": 2.5325,
            'a) 60 Hz: ft [Hz]': 282,
            'a) 60 Hz: Q': 40,
            'a) 60 Hz: |XL − XC| a la fundamental [Ω]': 1000,
            'a) 60 Hz: |Zf| a la fundamental [Ω]': 1000,
            'a) 60 Hz: potencia reactiva [Mvar]': 17.424,
            "b) 13.2 kV: R' [Ω]": 0.055714,
            "b) 13.2 kV: L' [mH]": 1.5093,
            "b) 13.2 kV: C' [µF]": 303.9,
            'b) 13.2 kV: ft [Hz]': 235,
            'b) 13.2 kV: Q': 40,
            'b) 13.2 kV: |XL − XC| a la fundamental [Ω]': 10,
            'b) 13.2 kV: |Zf| a la fundamental [Ω]': 10,
            'b) 13.2 kV: potencia reactiva [Mvar]': 17.424,
            "c) 13.2 kV y 60 Hz: R' [Ω]": 0.055714,
            "c) 13.2 kV y 60 Hz: L' [mH]": 1.2577,
            "c) 13.2 kV y 60 Hz: C' [µF]": 253.25,
            'c) 13.2 kV y 60 Hz: ft [Hz]': 282,
            'c) 13.2 kV y 60 Hz: Q': 40,
            'c) 13.2 kV y 60 Hz: |XL − XC| a la fundamental [Ω]': 10,
            'c) 13.2 kV y 60 Hz: |Zf| a la fundamental [Ω]': 10,
            'c) 13.2 kV y 60 Hz: potencia reactiva [Mvar]': 17.424,
        },
        REL,
    ),
}

SIN_CIRCUITO = {f'problema_de_practica_14_{k}' for k in (3, 4, 5, 6)}
CON_CIRCUITO = [archivo for archivo in ESPERADO if archivo not in SIN_CIRCUITO]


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
