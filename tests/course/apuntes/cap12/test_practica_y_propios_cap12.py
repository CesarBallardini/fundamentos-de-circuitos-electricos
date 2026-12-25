"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 12.

Cada uno tiene su .py y su .m, su .cir si tiene circuito, y su caja en los apuntes; las versiones se comparan con la
respuesta del libro (problemas de práctica) o con el resultado de los apuntes (ejemplos propios), con una tolerancia
de 1e-3 porque el libro da cuatro cifras. Donde el libro tiene una errata o redondea más que eso, el valor esperado
es el recalculado de los apuntes, con un comentario. Las netlists son análisis .ac de un solo punto.
"""

import cmath
import json
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap12'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap12-circuitos-trifasicos.md'
REL = 1e-3


def ang(modulo, grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(grados))


# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_12_1': (
        'problema de práctica 12.1',
        {'Van [V]': ang(110, 150), 'Vcn [V]': ang(110, -90)},
        REL,
    ),
    'problema_de_practica_12_2': (
        'problema de práctica 12.2',
        {
            'Vab [V]': ang(207.85, 60),
            'Vbc [V]': ang(207.85, -60),
            'Vca [V]': ang(207.85, 180),
            'Ia [A]': ang(3.75, -8.66),
            'Ib [A]': ang(3.75, -128.66),
            'Ic [A]': ang(3.75, 111.34),  # el libro escribe −111.34° (errata)
            'Vab en los bornes del generador [V]': ang(204.60, 60.03),  # apuntes
        },
        REL,
    ),
    'problema_de_practica_12_3': (
        'problema de práctica 12.3',
        {
            'IAB [A]': ang(9, -60),
            'IBC [A]': ang(9, -180),
            'ICA [A]': ang(9, 60),
            'Ia [A]': ang(15.59, -90),
            'Ib [A]': ang(15.59, 150),  # el libro escribe −150° (errata)
            'Ic [A]': ang(15.59, 30),
            'Ia por fase [A]': ang(15.59, -90),
        },
        REL,
    ),
    'problema_de_practica_12_4': (
        'problema de práctica 12.4',
        {
            'IAB [A]': ang(13, 65),
            'VAB [V]': ang(281.02, 98.69),  # el libro escribe 281.5 V (errata)
            'Ia [A]': ang(22.5, 35),
        },
        REL,
    ),
    'problema_de_practica_12_5': (
        'problema de práctica 12.5',
        {
            'Van [V]': ang(138.56, -15),  # apuntes
            'Ia [A]': ang(7.21, -66.34),
            'Ib [A]': ang(7.21, 173.66),  # el libro escribe −173.66° (errata)
            'Ic [A]': ang(7.21, 53.66),
        },
        REL,
    ),
    'problema_de_practica_12_6': (
        'problema de práctica 12.6',
        {
            'S fuente [VA]': -(1054 + 843.3j),
            'S carga [VA]': 1012 + 801.6j,
            'S impedancia interna [VA]': 16.8585 + 12.6439j,  # apuntes
            'S línea [VA]': 25.2878 + 29.5024j,  # apuntes
            'suma de potencias absorbidas [VA]': 0,
        },
        REL,
    ),
    'problema_de_practica_12_7': (
        'problema de práctica 12.7',
        {'IL [A]': 46.31, 'S [kVA]': 35.294, 'Q [kvar]': 18.592},  # S y Q, de los apuntes
        REL,
    ),
    'problema_de_practica_12_8': (
        'problema de práctica 12.8',
        {
            'S [kVA]': 56.47 + 47.29j,
            'fp': 0.7667,  # apuntes
            'Qc por capacitor [kvar]': 15.763,  # el libro redondea a 15.7 kvar
            'C por capacitor [µF]': 59.259,  # apuntes
            'IL con fp unitario [A]': 38.813,
            'IL sin el banco [A]': 50.624,  # apuntes
        },
        REL,
    ),
    'problema_de_practica_12_9': (
        'problema de práctica 12.9',
        {
            'IAB [A]': 16 + 8j,  # apuntes
            'IBC [A]': ang(12.5, -120),  # apuntes
            'ICA [A]': ang(20, 83.13),  # apuntes
            'Ia [A]': ang(18.05, -41.06),
            'Ib [A]': ang(29.15, -139.8),
            'Ic [A]': ang(31.87, 74.27),
            'S carga [VA]': 8900 + 800j,  # apuntes
        },
        REL,
    ),
    'problema_de_practica_12_10': (
        'problema de práctica 12.10',
        {
            'Ia [A]': ang(64, 80.1),
            'Ib [A]': ang(38.1, -60),
            'Ic [A]': ang(42.5, 225),
            'P [W]': 4840,
            'S carga [VA]': 4840 - 4840j,  # apuntes
        },
        REL,
    ),
    'problema_de_practica_12_11': (
        'problema de práctica 12.11',
        {
            'Ia [A]': ang(8.547, 28.73),  # apuntes
            'IbB [A]': ang(8.547, -91.27),
            'VAN [V]': ang(100.9, 60.87),
        },
        REL,
    ),
    'problema_de_practica_12_12': (
        'problema de práctica 12.12',
        {'Ica [A]': ang(24.68, -90), 'IcC [A]': ang(37.25, 83.8), 'IAB [A]': ang(15.556, -75)},
        REL,
    ),
    'problema_de_practica_12_13': (
        'problema de práctica 12.13',
        {
            'P1 [W]': 2722,
            'P2 [W]': 0,
            'P3 [W]': 6177,
            'PT [W]': 8899,
            'PT por resistores [W]': 8900,  # apuntes
        },
        REL,
    ),
    'problema_de_practica_12_14': (
        'problema de práctica 12.14',
        {
            'PT [W]': 240,
            'QT [var]': 2355.6,
            'fp': 0.1014,
            'Zp [Ω]': ang(18.272, 84.18),  # el libro escribe 18.25 Ω, con IL redondeada a 6.58 A
            'P1 con la impedancia hallada [W]': -560,
            'P2 con la impedancia hallada [W]': 800,
        },
        REL,
    ),
    'problema_de_practica_12_15': (
        'problema de práctica 12.15',
        {
            'P1 [W]': 6166,
            'P2 [W]': 802.1,
            'PT [W]': 6968,
            'QT [var]': -9291,
            'QT por la impedancia [var]': -9291,
        },
        REL,
    ),
    'propio_12_2': (
        'ejemplo propio 12.2',
        {
            'Van [V]': 7621.0,
            'ZY [Ω]': 52.27 + 25.32j,
            'Ia [A]': ang(123.74, -27.41),
            'VAN [V]': ang(7186.9, -1.57),
            'VAB [V]': ang(12448, 28.43),
            'caída relativa': 0.0570,
            'S carga [kVA]': 2401.2 + 1162.9j,
            'S barra [kVA]': 2511.4 + 1302.6j,
            'S línea [kVA]': 110.25 + 139.64j,
            'rendimiento': 0.956,
        },
        REL,
    ),
    'propio_12_4': (
        'ejemplo propio 12.4',
        {
            'Q1 [kvar]': 132.29,
            'Q2 [kvar]': 49.30,
            'QC [kvar]': 82.98,
            'CΔ [µF]': 609.8,
            'CY [µF]': 1829,
            'I de cada capacitor en delta [A]': 72.79,
            'I de cada capacitor en estrella [A]': 126.08,
            'IL sin el banco [A]': 303.87,
            'IL con el banco [A]': 239.90,
            'ZY de la planta [Ω]': 0.5415 + 0.4776j,
            'Ia con el banco [A]': 227.90 - 74.91j,
            'B [S]': 0.5747,
        },
        REL,
    ),
    'propio_12_6': (
        'ejemplo propio 12.6',
        {
            'ZC [Ω]': 11.73 + 8.80j,
            'Ia [A]': ang(20, 0),
            'Ib [A]': ang(10, -120),
            'Ic [A]': ang(15, 83.13),
            'In [A]': ang(17.91, 20.36),
            'S con neutro [VA]': 9240 + 1980j,
            'VNn [V]': ang(91.75, 32.45),
            'VAN con el neutro cortado [V]': ang(150.8, -19.05),
            'VBN con el neutro cortado [V]': ang(304.3, -128.01),
            'VCN con el neutro cortado [V]': ang(234.7, 142.99),
            '|Ia| con el neutro cortado [A]': 13.71,
            '|Ib| con el neutro cortado [A]': 13.83,
            '|Ic| con el neutro cortado [A]': 16.00,
            'Pa con el neutro cortado [W]': 2068,
            'Pb con el neutro cortado [W]': 4210,
            'Pc con el neutro cortado [W]': 3005,
            'S con el neutro cortado [VA]': 9282.9 + 2253.7j,
            '|VAB| con el neutro cortado [V]': 381.05,
        },
        REL,
    ),
    'propio_12_7': (
        'ejemplo propio 12.7',
        {
            'I0 [A]': ang(5.971, 20.36),
            'I1 [A]': 14 - 3j,
            'I2 [A]': ang(1.006, 66.46),
            'desbalance |I2|/|I1|': 0.0703,
            'S por secuencia positiva [VA]': 9240 + 1980j,
            'I1 con el neutro cortado [A]': ang(14.474, -13.65),
            'I2 con el neutro cortado [A]': ang(1.531, -136.11),
            'V0 con el neutro cortado [V]': ang(91.75, -147.55),
            'V1 con el neutro cortado [V]': ang(220, 0),
            'I1 de un conjunto abc de 10 A [A]': 10,
            'I2 de un conjunto acb de 10 A [A]': 10,
        },
        REL,
    ),
    'propio_12_9': (
        'ejemplo propio 12.9',
        {
            'P1 sin el banco [kW]': 36.81,
            'P2 sin el banco [kW]': 113.19,
            'QT sin el banco [kvar]': 132.29,
            'P1 con el banco [kW]': 60.77,
            'P2 con el banco [kW]': 89.23,
            'QT con el banco [kvar]': 49.30,
            'P1 del motor [kW]': -5.015,  # los apuntes escriben −5.02 kW
            'P2 del motor [kW]': 17.02,
            'QT del motor [kvar]': 38.16,
            'P1 con neutro [W]': 6600,
            'P2 con neutro [W]': 5674.7,
            'error de la suma de las dos lecturas [W]': 3034.7,
            'Pa con tres wattímetros [W]': 4400,
            'Pb con tres wattímetros [W]': 2200,
            'Pc con tres wattímetros [W]': 2640,
            'P1 con el neutro cortado [W]': 3424.7,
            'P2 con el neutro cortado [W]': 5858.3,
        },
        REL,
    ),
}

SIN_CIRCUITO = {'problema_de_practica_12_1', 'problema_de_practica_12_7', 'propio_12_7'}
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
