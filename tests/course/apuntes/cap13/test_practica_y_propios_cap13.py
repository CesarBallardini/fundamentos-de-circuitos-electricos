"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 13.

Cada uno tiene su .py y su .m, y un .cir si es un circuito que ngspice resuelve, y su caja en los apuntes; las
versiones se comparan con la respuesta del libro (las claves marcadas «libro») o con el resultado de los apuntes,
con una tolerancia de 1e-3 porque el libro da cuatro cifras. Las netlists son análisis .ac de un solo punto; los
transformadores ideales son el subcircuito de fuentes controladas de los apuntes. El problema de práctica 13.3 se
compara con 9.806 J (el libro escribe 9.85 J, errata) y el 13.16 se resuelve con Rs = 2.5 kΩ (el enunciado dice
2.5 Ω, errata).
"""

import json
import pathlib
import re

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap13'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap13-circuitos-magneticamente-acoplados.md'
REL = 1e-3

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_13_1': (
        'problema de práctica 13.1',
        {
            'I1 [A]': 0.59694 + 0.30597j,
            'I2 [A]': 0.00059994 - 0.059994j,
            'Vo [V]': 0.0059994 - 0.59994j,
            'P fuente [W]': 1.8358,
            'P resistores [W]': 1.8358,
        },
        REL,
    ),
    'problema_de_practica_13_2': (
        'problema de práctica 13.2',
        {
            'I1 [A]': 0.12862 + 2.1428j,
            'I2 [A]': 0.19292 + 3.2142j,
            'P fuente [W]': 23.04,
            'P 5 Ω [W]': 23.04,
        },
        REL,
    ),
    'problema_de_practica_13_3': (
        'problema de práctica 13.3',
        {
            'k': 0.7071,  # libro
            'I1 [A]': 3.8462 + 0.76923j,
            'I2 [A]': 1.5385 + 2.3077j,
            'i1(1.5 s) [A]': -3.917,  # libro
            'i2(1.5 s) [A]': -1.8486,  # libro
            'w(1.5 s) [J]': 9.8056,
            'w con las corrientes por los puntos [J]': 9.8056,
        },
        REL,
    ),
    'problema_de_practica_13_4': (
        'problema de práctica 13.4',
        {
            'Z22 [Ω]': 6.0 + 8.0j,
            'ZR [Ω]': 0.54 - 0.72j,
            'Zent [Ω]': 4.54 + 7.28j,  # libro
            'I [A]': 0.61676 - 0.989j,
            'I1 por lazos [A]': 0.61676 - 0.989j,
            'I2 por lazos [A]': -0.32604 + 0.12634j,
            'P fuente [W]': 6.1676,
            'P resistores [W]': 6.1676,
        },
        REL,
    ),
    'problema_de_practica_13_5': (
        'problema de práctica 13.5',
        {
            'L1 L2 − M² [H²]': 36.0,
            'LA [H]': 18.0,  # libro
            'LB [H]': 4.5,  # libro
            'LC [H]': 18.0,  # libro
            'a-b con c-d abierto, bobinas [H]': 10.0,
            'a-b con c-d abierto, red Π [H]': 10.0,
            'a-b con c-d en cortocircuito, bobinas [H]': 9.0,
            'a-b con c-d en cortocircuito, red Π [H]': 9.0,
            'c-d con a-b en cortocircuito, bobinas [H]': 3.6,
            'c-d con a-b en cortocircuito, red Π [H]': 3.6,
        },
        REL,
    ),
    'problema_de_practica_13_6': (
        'problema de práctica 13.6',
        {
            'jωLa [Ω]': 2.0j,
            'jωLb [Ω]': 3.0j,
            'jωLc [Ω]': 3.0j,
            'I1 [A]': 8.4706 - 9.8824j,
            'I2 [A]': 2.8235 + 0.70588j,
            'I1 con las bobinas acopladas [A]': 8.4706 - 9.8824j,
            'I2 con las bobinas acopladas [A]': 2.8235 + 0.70588j,
        },
        REL,
    ),
    'problema_de_practica_13_7': (
        'problema de práctica 13.7',
        {
            'n': 0.033333,
            'N1/N2': 30.0,  # libro
            'S [kVA]': 9.9,  # libro
            'I2 [A]': 90.0,  # libro
            'S con el secundario [kVA]': 9.9,
        },
        REL,
    ),
    'problema_de_practica_13_8': (
        'problema de práctica 13.8',
        {
            'I2 [A]': -6.6667 - 3.3333j,
            'I1 [A]': 26.667 + 13.333j,
            'Vo [V]': -80.0 + 160.0j,  # libro
            'S [VA]': 2666.7 - 1333.3j,
            'I1 con la carga reflejada [A]': 26.667 + 13.333j,
            'S absorbida por los elementos [VA]': 2666.7 - 1333.3j,
        },
        REL,
    ),
    'problema_de_practica_13_9': (
        'problema de práctica 13.9',
        {
            'Va [V]': 11.077,
            'Vb [V]': -22.154,
            'Vc [V]': -12.923,
            'I1 [A]': 9.2308,
            'Vo [V]': 24.0,  # libro
            'P fuente [W]': 733.85,
            'P resistores [W]': 733.85,
            'P primario [W]': 102.25,
            'P secundario, entregada [W]': 102.25,
        },
        REL,
    ),
    'problema_de_practica_13_10': (
        'problema de práctica 13.10',
        {
            'I devanado de 120 V [A]': 0.5,
            'I devanado de 10 V [A]': 6.0,
            'V salida [V]': 130.0,
            'I fuente [A]': 6.5,
            'S autotransformador [VA]': 780.0,  # libro
            'S con la entrada [VA]': 780.0,
            'S de los devanados [VA]': 60.0,
        },
        REL,
    ),
    'problema_de_practica_13_11': (
        'problema de práctica 13.11',
        {
            'I1 [A]': 12.8,  # libro
            'I2 [A]': 20.0,  # libro
            'Io [A]': 7.2,  # libro
            'amperes-vuelta por volt, parte serie [A]': 5.76,
            'amperes-vuelta por volt, parte común [A]': 5.76,
        },
        REL,
    ),
    'problema_de_practica_13_12': (
        'problema de práctica 13.12',
        {
            'ILs [kA]': 2.1736,  # libro
            'n': 0.02,  # libro
            'ILp [A]': 43.47,  # libro
            'S por transformador [MVA]': 15.69,  # libro
            'S de la planta [MVA]': 47.059,
            '√3 VLp ILp [MVA]': 47.059,
        },
        REL,
    ),
    'problema_de_practica_13_13': (
        'problema de práctica 13.13',
        {
            'M [H]': 1.7889,
            'IA [A]': 0.22879 + 0.09231j,
            'IB [A]': -0.03928 - 0.068919j,
            'Io [A]': 0.036834 + 0.093569j,
            '|io| [A]': 0.10056,
            '∠io [°]': 68.513,
            'P fuente [W]': 0.87111,
            'P resistores [W]': 0.87111,
        },
        REL,
    ),
    'problema_de_practica_13_14': (
        'problema de práctica 13.14',
        {
            'V1 [V]': 55.372 + 30.247j,
            'V2 [V]': -83.057 - 45.371j,
            'VC [V]': -5.8619 - 37.461j,
            'S fuente [VA]': 834.53 + 272.59j,
            'S absorbida por los elementos [VA]': 834.53 + 272.59j,
            'S primario [VA]': 225.68 + 94.849j,
            'S secundario, entregada [VA]': 225.68 + 94.849j,
        },
        REL,
    ),
    'problema_de_practica_13_15': (
        'problema de práctica 13.15',
        {
            'N1/N2': 110.0,  # libro
            'n': 0.0090909,
            'tensión de la línea con la lectura [kV]': 13.2,
        },
        REL,
    ),
    'problema_de_practica_13_16': (
        'problema de práctica 13.16',
        {
            'n': 0.2,  # libro
            'Zent [Ω]': 2500.0,
            'V1 [V]': 15.0,
            'VL [V]': 3.0,  # libro
            'P carga [mW]': 90.0,
            'Pmáx = Vs²/(4 Rs) [mW]': 90.0,
            'P primario [mW]': 90.0,
            'n con Rs = 2.5 Ω': 6.3246,
            'VL con Rs = 2.5 Ω [V]': 94.868,
        },
        REL,
    ),
    'problema_de_practica_13_17': (
        'problema de práctica 13.17',
        {
            'P total [kW]': 5.57,  # libro
            'Ip [A]': 2.321,  # libro
            'I mitad del televisor [A]': 21.667,
            'I mitad de las lámparas [A]': 24.75,
            'I conductor central [A]': 3.0833,
            'amperes-vuelta del secundario': 1671.0,
            'amperes-vuelta del primario': 1671.0,
        },
        REL,
    ),
    'propio_13_1': (
        'ejemplo propio 13.1',
        {
            'Zc [Ω]': 10.454 + 5.0633j,
            "Zc' [Ω]": 1045.4 + 506.33j,
            "Za' [Ω]": 40.0 + 80.0j,
            'Zent [Ω]': 1085.4 + 586.33j,
            'I1 [A]': 54.352 - 29.36j,
            'I2 [A]': 543.52 - 293.6j,
            'Vc [V]': 7168.7 - 317.38j,
            '|Vc| [V]': 7175.8,
            '∠Vc [°]': -2.535,
            'Vc entre fases [kV]': 12.429,
            'caída [%]': 5.8426,
            'S barra [MVA]': 12.427 + 6.7125j,
            'S carga [MVA]': 11.969 + 5.7967j,
            'S alimentador [MVA]': 0.45794 + 0.91587j,
            '|S carga| [MVA]': 13.298,
            'I2 desde 13.2 kV [A]': 543.52 - 293.6j,
        },
        REL,
    ),
    'propio_13_2': (
        'ejemplo propio 13.2',
        {
            'r': 0.0045,
            'x': 0.099899,
            'X/R': 22.2,
            'ZT en 132 kV [Ω]': 1.9602 + 43.516j,
            'ZT en 13.2 kV [Ω]': 0.019602 + 0.43516j,
            'In en 132 kV [A]': 174.95,
            'tensión del ensayo en 132 kV [kV]': 13.2,
            'za': 0.091827 + 0.18365j,
            'zc': 2.4 + 1.1624j,
            'i': 0.29995 - 0.17374j,
            '|i|': 0.34664,
            '∠i [°]': -30.08,
            '|vc|': 0.92437,
            '∠vc [°]': -4.2384,
            'I alimentador [A]': 606.46,
            'I en 132 kV [A]': 60.646,
            'Vc entre fases [kV]': 12.202,
            '|v bornes|': 0.98173,
            '∠v bornes [°]': -1.7034,
            'V bornes entre fases [kV]': 12.959,
            'S desde 132 kV [MVA]': 11.998 + 6.9496j,
            'pérdidas del transformador [MVA]': 0.021628 + 0.48015j,
            'icc': 10.0,
            'Icc en 13.2 kV [kA]': 17.495,
            'Scc [MVA]': 400.0,
            'I en 132 kV, en ohms [A]': 60.646,
            'Vc en ohms, entre fases [kV]': 12.202,
        },
        REL,
    ),
    'propio_13_3': (
        'ejemplo propio 13.3',
        {
            'IH [A]': 656.08,
            'IL [A]': 1312.2,
            'I devanado común [A]': 656.08,
            'V devanado serie [kV]': 38.105,
            'V devanado común [kV]': 38.105,
            'S devanado serie [MVA]': 75.0,
            'S devanado común [MVA]': 75.0,
            'S (1 − VL/VH) [MVA]': 75.0,
            'fracción 132/66 kV': 0.5,
            'fracción 132/13.2 kV': 0.9,
            'R de la carga por fase [Ω]': 29.04,
        },
        REL,
    ),
    'propio_13_4': (
        'ejemplo propio 13.4',
        {
            'n': 0.17321,
            'VAB [kV]': 114.32 + 66.0j,
            'Vab [kV]': 13.2 + 0.0j,
            'Van [kV]': 6.6 - 3.8105j,
            'desfase Vab − VAB [°]': -30.0,
            'Ia [A]': 1136.4 - 656.08j,
            '|Ia| [A]': 1312.2,
            'Iab [A]': 757.58 - 5.6843e-14j,
            'IA [A]': 131.22 - 9.8456e-15j,
            'P con el lado de 132 kV [MW]': 30.0,
            'diferencia en vacío': 0.51764,
            'corriente circulante': 2.5882,
            'desfase para la corriente nominal [°]': 11.478,
            'R de la carga por fase [Ω]': 5.808,
        },
        REL,
    ),
}

SIN_CIRCUITO = {
    'problema_de_practica_13_5',
    'problema_de_practica_13_7',
    'problema_de_practica_13_10',
    'problema_de_practica_13_12',
    'problema_de_practica_13_15',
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
