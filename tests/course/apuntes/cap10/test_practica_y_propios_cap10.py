"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 10.

Cada uno tiene su .py, su .m y su .cir, y su caja en los apuntes; las versiones se comparan con la respuesta del libro
(problemas de práctica) o con el resultado de los apuntes (ejemplos propios), con una tolerancia de 1e-3 porque el
libro da cuatro cifras. Las netlists son análisis .ac de un solo punto; las de la red de tres barras usan las
inductancias de cinco cifras de la diapositiva «La red de tres barras en ngspice», y se comparan con 2e-3.
"""

import cmath
import json
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap10'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap10-analisis-senoidal-en-estado-estable.md'
REL = 1e-3


def ang(modulo, grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(grados))


# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_10_1': (
        'problema de práctica 10.1',
        {
            # El libro da las tensiones en seno: 11.32 sen(2t + 60.01°) y 33.02 sen(2t + 57.12°) V
            # (los módulos son 11.327 y 33.024 V; el libro redondea la última cifra de los ángulos).
            'V1 [V]': ang(11.32, 60.01 - 90),
            'V2 [V]': ang(33.02, 57.12 - 90),
            'fase de v1 en seno [°]': 60.01,
            'fase de v2 en seno [°]': 57.12,
        },
        REL,
    ),
    'problema_de_practica_10_2': (
        'problema de práctica 10.2',
        # El libro escribe 3.376∠165.7° V; el cálculo da 3.378∠165.72° V.
        {'V1 [V]': ang(19.36, 69.67), 'V2 [V]': ang(3.376, 165.7)},
        REL,
    ),
    'problema_de_practica_10_3': (
        'problema de práctica 10.3',
        {
            'I1 [A]': -0.4961 - 1.0859j,  # apuntes
            'I2 [A]': -2.4199 + 0.4492j,  # apuntes
            'Io [A]': ang(1.194, 65.45),
            'Io por análisis nodal [A]': ang(1.194, 65.45),
        },
        REL,
    ),
    'problema_de_practica_10_4': (
        'problema de práctica 10.4',
        {'I2 [A]': 3.3730 + 0.2367j, 'I3 [A]': 5.3730 + 0.2367j, 'Io [A]': ang(5.075, 5.943)},
        REL,
    ),
    'problema_de_practica_10_5': (
        'problema de práctica 10.5',
        {
            'Io con la fuente de tensión [A]': 0.0797 + 0.5560j,  # apuntes
            'Io con la fuente de corriente [A]': 0.4164 + 0.5300j,  # apuntes
            'Io [A]': ang(1.194, 65.45),
        },
        REL,
    ),
    'problema_de_practica_10_6': (
        'problema de práctica 10.6',
        {
            # vo = 4.631 sen(5t − 81.12°) + 1.051 cos(10t − 86.24°) V; el segundo módulo es 1.0504 V.
            'Vo a 5 rad/s [V]': ang(4.631, -81.12 - 90),
            'Vo a 10 rad/s [V]': ang(1.051, -86.24),
            'fase en seno del término de 5 rad/s [°]': -81.12,
        },
        REL,
    ),
    'problema_de_practica_10_7': (
        'problema de práctica 10.7',
        {
            'Vs [V]': 12 + 16j,
            'Is2 [A]': 1 + 3j,
            'Io [A]': ang(3.288, 99.46),
            'Io por divisores en el circuito original [A]': ang(3.288, 99.46),
        },
        REL,
    ),
    'problema_de_practica_10_8': (
        'problema de práctica 10.8',
        {
            'Zth [Ω]': 12.4 - 3.2j,
            'Vth [V]': ang(18.97, -51.57),
            'Isc [A]': 1.1818 - 0.8936j,  # apuntes
            'Vth/Isc [Ω]': 12.4 - 3.2j,
        },
        REL,
    ),
    'problema_de_practica_10_9': (
        'problema de práctica 10.9',
        {
            # El libro escribe 4.473∠−7.64° Ω; el módulo es 4.4721 Ω.
            'Vth [V]': ang(7.35, 72.9),
            'Zth [Ω]': ang(4.473, -7.64),
            'Isc [A]': 0.2703 + 1.6216j,  # apuntes
            'Vth/Isc [Ω]': ang(4.473, -7.64),
        },
        REL,
    ),
    'problema_de_practica_10_10': (
        'problema de práctica 10.10',
        {
            'ZN [Ω]': 3.176 + 0.706j,
            'IN [A]': ang(8.396, -32.68),
            'Io [A]': ang(1.971, -2.101),
            'Io con el circuito completo [A]': ang(1.971, -2.101),
        },
        REL,
    ),
    'problema_de_practica_10_11': (
        'problema de práctica 10.11',
        # vo = 0.667 sen 5000t V e io = 66.67 sen 5000t µA: fasores a −90°.
        {'Vo [V]': ang(0.667, -90), 'io [µA]': ang(66.67, -90)},
        REL,
    ),
    'problema_de_practica_10_12': (
        'problema de práctica 10.12',
        {'G': ang(1.015, -5.599), '|G|': 1.015, 'fase [°]': -5.599},
        REL,
    ),
    'problema_de_practica_10_13': (
        'problema de práctica 10.13',
        # Con la fuente de 10 V (la figura dice A; errata). El libro escribe 0.2682 V; el módulo es 0.26827 V.
        {'Vo [V]': ang(0.2682, -154.6), 'Io [mA]': ang(0.544, -55.12)},
        REL,
    ),
    'problema_de_practica_10_14': (
        'problema de práctica 10.14',
        {
            # El libro escribe 9.842 V y 158°; el cálculo da 9.8413 V e Ix = 2.5845∠157.98° A.
            'Vx [V]': ang(9.842, 44.78),
            'Ix [A]': ang(2.584, 158),
            'suma de potencias complejas absorbidas [VA]': 0j,
        },
        REL,
    ),
    'problema_de_practica_10_15': (
        'problema de práctica 10.15',
        {
            # El libro escribe 10 µF; (1 + 1000) · 10 nF = 10.01 µF.
            'ganancia del inversor': -1000,
            'Ceq [µF]': 10.01,
            'Ii con 1 V a 1 kHz [mA]': 62.89j,  # apuntes, con la entrada de prueba supuesta
            'Ceq desde Ii [µF]': 10.01,
        },
        REL,
    ),
    'problema_de_practica_10_16': (
        'problema de práctica 10.16',
        {'RC [µs]': 2.5, 'fo [kHz]': 63.66, 'V2/Vo en fo': 1 / 3},
        REL,
    ),
    'propio_10_1': (
        'ejemplo propio 10.1',
        {
            'Y11 [mS]': 14.3349 - 87.7829j,
            'Y12 [mS]': -8.6009 + 28.6697j,
            'Y22 [mS]': 26.9495 - 74.9174j,
            'Y33 [mS]': 19.4954 - 189.9847j,
            'V1 [kV]': 109.9778 + 2.8740j,
            'V2 [kV]': 106.1429 - 5.2738j,
            'V3 [kV]': 107.9378 - 1.0527j,
            'I12 [A]': ang(269.54, -8.51),
            'I13 [A]': ang(88.30, -10.75),
            'I23 [A]': ang(219.67, 173.66),
            'IG [A]': ang(357.79, -9.06),
            'IR [A]': ang(131.81, -3.38),
            'IC [A]': ang(508.96, -19.54),
            'IB [A]': ang(106.27, 87.16),
        },
        REL,
    ),
    'propio_10_3': (
        'ejemplo propio 10.3',
        {
            'I12 con el generador solo [A]': ang(938.92, -73.587),
            'I12 con la red externa sola [A]': ang(860.79, 89.915),
            'I12 [A]': ang(269.54, -8.51),
            'I12 con la red externa a −3° [A]': ang(314.33, -7.52),
            'Z22 a 250 Hz [Ω]': ang(121.225, 76.20),
            'V2 a 250 Hz [V]': ang(3030.6, 76.20),
            'Z22 a 250 Hz sin el banco [Ω]': ang(75.99, 81.40),
            'V2 a 250 Hz sin el banco [V]': ang(1900, 81.40),
            'h de la resonancia': 8.28,
            '|Z22| en la resonancia [Ω]': 1166.1,
            'X_red [Ω]': 18.66,
            'h estimado': 7.32,
        },
        REL,
    ),
    'propio_10_4': (
        'ejemplo propio 10.4',
        {
            'V1 [kV]': 109.9778 + 2.8740j,
            'V2 [kV]': 106.1429 - 5.2738j,
            'V3 [kV]': 107.9378 - 1.0527j,
            'IN [A]': ang(4480, -84),
            'IG en la forma de Thevenin [A]': ang(357.79, -9.06),
            'IG en la forma de Norton [A]': 353.328 - 56.346j,
            'I por la reactancia en la forma de Norton [A]': 114.960 - 4399.112j,
            'Q de la reactancia en la forma serie [Mvar]': 4.8,
            'Q de la reactancia en la forma paralelo [Mvar]': 726.2,
            'S en los bornes [MVA]': 58.04 + 10.82j,
        },
        REL,
    ),
    'propio_10_7': (
        'ejemplo propio 10.7',
        {
            'Zth [Ω]': 5.1157 + 17.8007j,
            'Vth [kV]': ang(106.27, -2.84),
            'Icc [A]': 1309.23 - 5586.58j,
            'Icc eficaz [A]': 4057.3,
            'Scc [MVA]': 927.6,
            'V2 con la carga nueva [kV]': ang(103.716, -4.931),
            'I de la carga nueva [A]': ang(248.35, -21.63),
            'Zth sin la línea 1-3 [Ω]': ang(18.64, 74.01),
            'Vth sin la línea 1-3 [kV]': ang(106.36, -2.72),
            'Icc sin la línea 1-3 [A]': ang(4035.3 * math.sqrt(2), -2.72 - 74.01),
            'Icc eficaz sin la línea 1-3 [A]': 4035.3,
            'Scc sin la línea 1-3 [MVA]': 922.6,
            'Zth sin la línea 2-3 [Ω]': ang(46.45, 65.77),
            'Vth sin la línea 2-3 [kV]': ang(101.93, -7.65),
            'Icc sin la línea 2-3 [A]': ang(2194.5, -73.42),
            'Icc eficaz sin la línea 2-3 [A]': 1551.7,
            'Scc sin la línea 2-3 [MVA]': 354.8,
        },
        REL,
    ),
}

SIN_CIRCUITO: set[str] = set()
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
