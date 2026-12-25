"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 11.

Cada uno tiene su .py y su .m, y un .cir si es un circuito que ngspice resuelve, y su caja en los apuntes; las
versiones se comparan con la respuesta del libro (problemas de práctica) o con el resultado de los apuntes (ejemplos
propios), con una tolerancia de 1e-3 porque el libro da cuatro cifras. Las netlists son análisis .ac de un solo
punto; las de 11.5, 11.6 y 11.13 comprueban el circuito con la carga o la fuente encontradas.
"""

import cmath
import json
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap11'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap11-analisis-de-potencia-de-ca.md'
REL = 1e-3


def ang(modulo, grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(grados))


# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_11_1': (
        'problema de práctica 11.1',
        {'P [W]': 385.7, 'p(t) amplitud [W]': 600.0, 'p(t) frecuencia [rad/s]': 20.0, 'p(t) fase [°]': -10.0},
        REL,
    ),
    'problema_de_practica_11_2': (
        'problema de práctica 11.2',
        {
            'Q [VAR]': -374.6,
            'V [V]': ang(200, 8),  # apuntes
            'P [W]': 927.2,
            'P con V e I [W]': 927.2,
        },
        REL,
    ),
    'problema_de_practica_11_3': (
        'problema de práctica 11.3',
        {
            'S resistor más inductor [VA]': 9.6 + 3.2j,  # apuntes
            '|I| [A]': 2.5298,  # apuntes
            '∠I [°]': 26.57,  # apuntes
            'P 3 Ω [W]': 9.6,
            'P inductor [W]': 0.0,
            'P fuente, entregada [W]': 9.6,
            'S fuente, entregada [VA]': 9.6 + 3.2j,  # apuntes
        },
        REL,
    ),
    'problema_de_practica_11_4': (
        'problema de práctica 11.4',
        {
            'Va [V]': 16 - 32j,  # apuntes
            'P fuente de 40 V [W]': -60.0,
            'P fuente de j20 V [W]': -40.0,
            'P 8 Ω [W]': 100.0,
            'P inductor [W]': 0.0,
            'P capacitor [W]': 0.0,
            'Q fuente de 40 V [VAR]': 80.0,  # apuntes
            'Q fuente de j20 V [VAR]': -130.0,  # apuntes
            'suma de potencias complejas absorbidas [VA]': 0j,
        },
        REL,
    ),
    'problema_de_practica_11_5': (
        'problema de práctica 11.5',
        {
            'Vth [V]': 3.9024 - 4.8780j,  # apuntes
            'Zth [Ω]': 3.415 + 0.7317j,
            'ZL [Ω]': 3.415 - 0.7317j,
            'Pmáx [W]': 1.429,
            'P en ZL [W]': 1.429,
        },
        REL,
    ),
    'problema_de_practica_11_6': (
        'problema de práctica 11.6',
        # El libro redondea RL = 29.983 Ω a 30 Ω y escribe 6.863 W; el cálculo da 6.862 W.
        {
            'Vth [V]': ang(35.980, -31.91),
            'P con 0.9 RL [W]': 6.838,
            'P con 1.1 RL [W]': 6.842,  # apuntes
            'Zth [Ω]': 17.181 - 24.573j,
            'RL [Ω]': 30.0,
            'P [W]': 6.863,
            'P con la expresión cerrada [W]': 6.863,
        },
        REL,
    ),
    'problema_de_practica_11_7': (
        'problema de práctica 11.7',
        {'Im/√3 [A]': 2.309, 'Irms [A]': 2.309, 'P 9 Ω [W]': 48.0},
        REL,
    ),
    # El libro escribe 5.334 W, con el valor eficaz redondeado; 32/6 = 5.333 W.
    'problema_de_practica_11_8': (
        'problema de práctica 11.8',
        {'Vrms numérico [V]': 5.657, 'Vrms [V]': 5.657, 'P 6 Ω [W]': 5.334},
        REL,
    ),
    'problema_de_practica_11_9': (
        'problema de práctica 11.9',
        {
            'S [VA]': 129.8 + 86.54j,
            '∠S [°]': 33.69,  # apuntes
            'fp': 0.832,
            'fp es': 'atrasado',
            '|S| [VA]': 156.0,
        },
        REL,
    ),
    'problema_de_practica_11_10': (
        'problema de práctica 11.10',
        {
            'Z [Ω]': 11.882 + 4.471j,  # apuntes
            'fp': 0.936,
            'fp es': 'atrasado',
            'Irms [A]': 3.1507,
            'P [W]': 118.0,
            'P de los resistores [W]': 118.0,
        },
        REL,
    ),
    'problema_de_practica_11_11': (
        'problema de práctica 11.11',
        {
            '∠S [°]': 70.0,
            'I² Z [VA]': 15.05 + 41.35j,
            'S [VA]': 15.05 + 41.35j,
            '|S| [VA]': 44.0,
            'P [W]': 15.05,
            'Q [VAR]': 41.35,
            'fp': 0.342,
            'fp es': 'atrasado',
            'Z [Ω]': 94.06 + 258.4j,
        },
        REL,
    ),
    'problema_de_practica_11_12': (
        'problema de práctica 11.12',
        {
            'P [kW]': 2.679,
            'S con la tensión [kVA]': 2.679 - 10j,  # apuntes
            'fp': 0.2588,
            'fp es': 'adelantado',
            '|S| [kVA]': 10.35,
            'V pico [kV]': 2.275,
        },
        REL,
    ),
    'problema_de_practica_11_13': (
        'problema de práctica 11.13',
        {
            'suma de las ramas [VA]': 1376 - 80j,
            'V [V]': ang(240.67, 21.45),
            'I [A]': 5.2 + 2.4j,  # apuntes
            'S 20 Ω [VA]': 656.0,
            'S rama 30 − j10 Ω [VA]': 480 - 160j,
            'S rama 60 + j20 Ω [VA]': 240 + 80j,
            'S total [VA]': 1376 - 80j,
        },
        REL,
    ),
    'problema_de_practica_11_14': (
        'problema de práctica 11.14',
        # El libro escribe −j0.4495 kVA; el cálculo da −j0.4491 kVA.
        {
            'S1 [kVA]': 2 - 1.7638j,
            'S2 [kVA]': 4 + 1.3147j,
            '|S| [kVA]': 6.0168,
            '|S1| + |S2| [kVA]': 6.877,  # apuntes
            'fp': 0.9972,
            'fp es': 'adelantado',
            'S [kVA]': 6 - 0.4495j,
        },
        REL,
    ),
    'problema_de_practica_11_15': (
        'problema de práctica 11.15',
        {
            'P [kW]': 225.9,
            'Qc [kVAR]': 140.0,
            'Ic [A]': 1272.7,
            'IL en cuadratura [A]': 1272.7,  # apuntes
            'C [mF]': 30.69,
        },
        REL,
    ),
    'problema_de_practica_11_16': (
        'problema de práctica 11.16',
        {
            'Z [Ω]': 8.32 + 3.76j,  # apuntes
            'I [A]': 13.0787 + 1.30098j,
            'P wattímetro [W]': 1437.0,
            'P de los resistores [W]': 1437.0,
        },  # I: apuntes
        REL,
    ),
    'problema_de_practica_11_17': (
        'problema de práctica 11.17',
        {
            'energía por el otro camino [USD]': 26_500.0,
            'cargo por demanda [USD]': 160_000.0,
            'cargo por energía [USD]': 26_500.0,
            'costo [USD]': 186_500.0,
        },
        REL,
    ),
    'problema_de_practica_11_18': (
        'problema de práctica 11.18',
        {
            'centésimas sobre 0.85': 3,
            'costo por el otro camino [USD]': 24_885.12,
            'W [kWh]': 416_000.0,
            'crédito [kWh]': 1248.0,
            'costo [USD]': 24_885.12,
        },
        REL,
    ),
    'propio_11_3': (
        'ejemplo propio 11.3',
        {
            'Irms [A]': 106.77,
            'THD [%]': 37.42,
            'P [kW]': 21.61,
            'S [kVA]': 24.56,
            'fp': 0.880,
            'fp de desplazamiento': 0.940,
            'pérdidas respecto de la fundamental': 1.14,
            'pico [A]': 190.74,
            't del pico [ms]': 0.1736,  # los apuntes escriben 0.174 ms
            'factor de cresta': 1.7865,  # los apuntes escriben 1.79
            'Irms numérico [A]': 106.771,
            'P numérico [kW]': 21.6129,
        },
        REL,
    ),
    'propio_11_4': (
        'ejemplo propio 11.4',
        {
            '|I| [A]': 474.3,
            '∠I [°]': 4.13,
            '|VB| entre fases [kV]': 128.84,
            'I [A]': ang(474.3, 4.13),
            'SA [MVA]': 108.16 - 7.81j,
            'SB [MVA]': 101.68 - 29.41j,
            'pérdidas [MVA]': 6.48 + 21.60j,
            'SA − SB [MVA]': 6.48 + 21.60j,
            'P sin resistencia [MW]': 110.5,
            'P máxima sin resistencia [MW]': 531.5,
            'QA sin resistencia [Mvar]': 24.636,  # los apuntes escriben 24.6 Mvar
            'X/R con QA nula': 4.485,  # los apuntes escriben 4.49
        },
        REL,
    ),
    'propio_11_5': (
        'ejemplo propio 11.5',
        {
            '|VB| [V]': 7274,
            '∠VB [°]': -2.5335,
            '|VC| [V]': 7196,
            '∠VC [°]': -3.5027,
            '∠I1 [°]': -21.162,
            '∠I2 [°]': -9.2133,
            'VB [V]': 7267.3 - 321.5j,
            'VC [V]': 7182.2 - 439.6j,
            '|I1| [A]': 178.15,
            '|I2| [A]': 72.32,
            'S fuente, entregada [kVA]': 3798.4 + 1470.4j,
            'S tramo 1 [kVA]': 114.26 + 228.51j,
            'S carga B [kVA]': 2116.7 + 1058.3j,
            'S tramo 2 [kVA]': 14.12 + 28.24j,
            'S carga C [kVA]': 1553.3 + 776.7j,
            'S banco [kVA]': -621.3j,
            'S absorbida en total [kVA]': 3798.4 + 1470.4j,
            'suma de las |S| absorbidas [kVA]': 5011.6,
            'fp de la fuente': 0.933,
        },
        REL,
    ),
    'propio_11_6': (
        'ejemplo propio 11.6',
        {
            'Xc [Ω]': 122.6,
            'I del capacitor [A]': 62.14,
            '|I| antes [A]': 168.2,
            'Q del alimentador antes [kvar]': 254.7,
            '∠VS antes [°]': 1.66,
            'VS entre fases antes [kV]': 14.09,
            '|I| después [A]': 138.1,
            'Q del alimentador después [kvar]': 171.7,
            '∠VS después [°]': 2.37,
            'VS entre fases después [kV]': 13.78,
            'I con fp 1 [A]': 131.22 + 0j,
            '|I| con fp 1 [A]': 131.2,
            'Q del alimentador con fp 1 [kvar]': 154.96,
            '|VS| con fp 1 [V]': 7827.7,
            '∠VS con fp 1 [°]': 2.883,
            'VS entre fases con fp 1 [kV]': 13.558,
            'Q1 [Mvar]': 2.407,
            'Q2 [Mvar]': 0.986,
            'Qc [Mvar]': 1.421,
            'C por fase [µF]': 25.96,
            'I antes [A]': 131.22 - 105.27j,
            'I después [A]': 131.22 - 43.13j,
            'pérdidas antes [kW]': 127.3,
            'pérdidas después [kW]': 85.85,
            'pérdidas con fp 1 [kW]': 77.48,
            '|VS| antes [V]': 8137.1,
            '|VS| después [V]': 7954.0,
            '|Vplanta| antes [V]': 7621.02,
            '|Vplanta| después [V]': 7621.02,
            'R de la planta [Ω]': 35.34,
            'L de la planta [mH]': 90.24,
        },
        REL,
    ),
    'propio_11_8': (
        'ejemplo propio 11.8',
        {
            'fp medio después': 0.96,
            'meses para pagar el banco': 1.966,
            'demanda en kVA con fp 0.742 [kVA]': 1618,
            'demanda en kVA con fp 0.96 [kVA]': 1250,
            'fp medio': 0.7415,
            'centésimas por debajo de 0.90': 15,
            'recargo [USD]': 5721.0,
            'factura [USD]': 44_111.0,
            'WQ con fp 0.96 [Mvarh]': 122.5,
            'Qc [Mvar]': 0.429,
            'costo del banco [USD]': 11_250.0,
            'factura después [USD]': 38_390.0,
        },
        REL,
    ),
}

SIN_CIRCUITO = {
    'problema_de_practica_11_1',
    'problema_de_practica_11_2',
    'problema_de_practica_11_7',
    'problema_de_practica_11_8',
    'problema_de_practica_11_9',
    'problema_de_practica_11_11',
    'problema_de_practica_11_12',
    'problema_de_practica_11_14',
    'problema_de_practica_11_15',
    'problema_de_practica_11_17',
    'problema_de_practica_11_18',
    'propio_11_3',
    'propio_11_8',
}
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
