"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 9.

Cada uno tiene su .py, su .m y, si ngspice puede calcular lo pedido, su .cir, y su caja en los apuntes; las versiones
se comparan con la respuesta del libro (problemas de práctica) o con el resultado de los apuntes (ejemplos propios).
Las netlists son análisis .ac de un solo punto. Los fasores se comparan como complejos: la tolerancia relativa acota
|obtenido − esperado|/|esperado|, así que cubre también el redondeo del ángulo.
"""

import cmath
import json
import math
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap09'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap09-senoides-y-fasores.md'


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados, como los imprime el libro."""
    return cmath.rect(modulo, math.radians(angulo_grados))


# Puente del problema de práctica 9.15 con 10 V (dato supuesto): los dos puntos medios quedan al mismo fasor.
Z2_PUENTE = 10 + 2j * math.pi * 6e6 * 0.25e-6
V_PUENTE = Z2_PUENTE / (4.8e3 + Z2_PUENTE) * 10

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_9_1': (
        'problema de práctica 9.1',
        {
            'amplitud': 5.0,
            'φ [°]': -60.0,
            'ω [rad/s]': 4 * math.pi,
            'T [s]': 0.5,
            'f [Hz]': 2.0,
            'φ en coseno [°]': -150.0,
        },
        1e-9,  # el libro da ω = 12.57 rad/s
    ),
    'problema_de_practica_9_2': (
        'problema de práctica 9.2',
        {'I1': fasor(4, 115), 'I2': fasor(5, -40), 'adelanto de i1 sobre i2 [°]': 155.0},
        1e-9,
    ),
    'problema_de_practica_9_3': ('problema de práctica 9.3', {'a) z': -15.5 - 13.67j, 'b) z': 8.293 + 2.2j}, 2e-4),
    'problema_de_practica_9_4': (
        'problema de práctica 9.4',
        {'a) V [V]': fasor(7, 220), 'b) I [A]': fasor(4, -80)},
        1e-9,
    ),
    'problema_de_practica_9_5': (
        'problema de práctica 9.5',
        {'a) V [V]': fasor(10, 210), 'b) I [A]': fasor(13, 22.62)},
        1e-4,
    ),
    'problema_de_practica_9_6': (
        'problema de práctica 9.6',
        {'V1 [V]': fasor(10, 120), 'V2 [V]': fasor(20, -45), 'V [V]': fasor(10.66, -30.95)},
        2e-4,
    ),
    'problema_de_practica_9_7': ('problema de práctica 9.7', {'coeficiente': 5 + 8j, 'V [V]': fasor(2.12, -88)}, 2e-4),
    'problema_de_practica_9_8': ('problema de práctica 9.8', {'I [mA]': fasor(30, 60)}, 1e-9),
    # El libro da las respuestas en seno; los fasores están en la referencia coseno.
    'problema_de_practica_9_9': (
        'problema de práctica 9.9',
        {
            'I [A]': fasor(1.118, -116.57),
            'V [V]': fasor(2.236, -26.57),
            'φi en seno [°]': -26.57,
            'φv en seno [°]': 63.43,
        },
        5e-4,
    ),
    'problema_de_practica_9_10': (
        'problema de práctica 9.10',
        {'Z2 ∥ Z3 [Ω]': 12.376 - 23.762j, 'Zent [Ω]': 32.38 - 73.76j},
        2e-4,
    ),
    'problema_de_practica_9_11': ('problema de práctica 9.11', {'Zp [Ω]': 2 + 4j, 'Vo [V]': fasor(7.071, -60)}, 1e-4),
    'problema_de_practica_9_12': (
        'problema de práctica 9.12',
        {
            'Zan [Ω]': 0.96 - 0.72j,
            'Zbn [Ω]': 0.32 + 3.76j,
            'Zcn [Ω]': -0.24 - 2.82j,
            'Z [Ω]': fasor(4.7141, -3.802),
            'I [A]': fasor(6.364, 3.802),
        },
        2e-4,
    ),
    # El libro da 3.33 V eficaces; el diseño da exactamente un tercio de la entrada.
    'problema_de_practica_9_13': (
        'problema de práctica 9.13',
        {
            'Z [Ω]': 2 - 6j,
            'V1/Vi': fasor(math.sqrt(2) / 3, -45),
            'Vo/V1': fasor(math.sqrt(2) / 2, -45),
            'Vo/Vi': fasor(1 / 3, -90),
            'Vo [V]': 10 / 3,
        },
        1e-9,
    ),
    # El libro redondea: 0.172 y 120.4°; sin redondear, 0.17161 y 120.39°.
    'problema_de_practica_9_14': (
        'problema de práctica 9.14',
        {'Z [Ω]': 9.2051 + 0.8324j, 'Vo [V]': fasor(0.172, -120.4), 'atraso [°]': 120.4},
        3e-3,
    ),
    'problema_de_practica_9_15': (
        'problema de práctica 9.15',
        {
            'Zx [Ω]': 2.5 * Z2_PUENTE,
            'Rx [Ω]': 25.0,
            'Lx [µH]': 0.625,
            'V1 [V]': V_PUENTE,
            'V2 [V]': V_PUENTE,
        },
        1e-9,
    ),
    'propio_9_1': (
        'ejemplo propio 9.1',
        {
            'ω [rad/s]': 100 * math.pi,
            'T [ms]': 20.0,
            'VA [kV]': fasor(107.78, 0),
            'VB [kV]': fasor(105.2, -12),
            'adelanto de vA sobre vB [°]': 12.0,
            'Δt [ms]': 0.6667,
            'vB(2 ms) con el fasor [kV]': 96.10,
            'vB(2 ms) con la expresión [kV]': 96.10,
            'VA − VB [kV]': fasor(22.41, 77.43),
            'máximo de vA − vB [kV]': 22.409,
        },
        2e-4,
    ),
    'propio_9_3': (
        'ejemplo propio 9.3',
        {
            'Z [Ω]': 9.6 + 32j,
            'L por km [mH/km]': 1.273,
            'L total [mH]': 101.86,
            'X/R': 32 / 9.6,
            'G [mS]': 8.601,
            'B [mS]': -28.67,
            'I [A]': fasor(670.8, 4.13),
            'VR [kV]': fasor(6.44, 4.13),
            'VX [kV]': fasor(21.46, 94.13),
        },
        1e-3,
    ),
    'propio_9_5': (
        'ejemplo propio 9.5',
        {
            'Ycarga [S]': 0.016 - 0.012j,
            'C [µF]': 38.20,
            'Vm [kV]': 10.778,
            'Icarga [A]': 172.44 - 129.33j,
            'Ibanco [A]': 129.33j,
            'Ialim [A]': 172.44,
            'reducción de la corriente [%]': 20.0,
            'reducción de las pérdidas [%]': 36.0,
        },
        2e-4,
    ),
    'propio_9_7': (
        'ejemplo propio 9.7',
        {
            'I1 con α = 0 [A]': fasor(600, -10),
            'I2 con α = 0 [A]': fasor(400, -10),
            'VB con α = 0 [kV]': fasor(100.38, -10.28),
            'Icirc con α = 4° [A]': fasor(90.07, 18.70),
            'I1 [A]': fasor(522.8, -14.75),
            'I2 [A]': fasor(481.0, -4.84),
            'VB [kV]': fasor(99.79, -8.59),
            '|I1| con α = 2° [A]': 560.5,
            '|I1| con α = −2° [A]': 640.9,
            'α para 550 A [°]': 2.55,
            'α con reparto igual [°]': 5.09,
            '|I1| = |I2| con reparto igual [A]': 503.1,
        },
        2e-3,  # los ángulos de α están escritos con tres cifras
    ),
}
# Los que no tienen netlist: aritmética de senoides y de complejos, o un elemento solo con su forma de onda dada.
SIN_CIRCUITO = {f'problema_de_practica_9_{n}' for n in range(1, 9)} | {'propio_9_1'}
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
    cajas.spice(HERE / f'{archivo}.cir', esperado, rel=max(rel, 1e-6))
