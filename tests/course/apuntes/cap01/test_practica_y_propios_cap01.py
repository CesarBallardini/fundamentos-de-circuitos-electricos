"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 1.

Cada uno tiene su .py y su .m, un .cir si su veredicto del inventario dice que ngspice lo calcula, y su caja en los
apuntes; las versiones se comparan con la respuesta del libro (problemas de práctica) o con el resultado de los
apuntes (ejemplos propios).
"""

import json
import math
import pathlib

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap01'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap01-conceptos-basicos.md'
INVENTARIO = json.loads((HERE / 'inventario.json').read_text(encoding='utf-8'))

_T15 = 60 * math.pi * 5e-3  # argumento de la corriente del problema de práctica 1.5 en t = 5 ms
_V15 = 10 + 25 / (60 * math.pi) * math.sin(_T15)

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_1_1': ('problema de práctica 1.1', {'q [C]': 3.204e-13}, 1e-9),
    'problema_de_practica_1_2': ('problema de práctica 1.2', {'i(0.5 s) [mA]': 20 * math.exp(-1)}, 1e-9),
    'problema_de_practica_1_3': ('problema de práctica 1.3', {'Q [C]': 20 / 3}, 1e-9),
    'problema_de_practica_1_4': ('problema de práctica 1.4', {'a) vab [V]': -15.0, 'b) vab [V]': 5.0}, 1e-9),
    'problema_de_practica_1_5': (
        'problema de práctica 1.5',
        {
            'a) p [W]': 50 * math.cos(_T15) ** 2,
            'b) v [V]': _V15,
            'b) p [W]': _V15 * 5 * math.cos(_T15),
        },
        1e-9,
    ),
    'problema_de_practica_1_6': ('problema de práctica 1.6', {'p [W]': 1800.0, 't [s]': 50 / 3}, 1e-9),
    'problema_de_practica_1_7': (
        'problema de práctica 1.7',
        {'p1 [W]': -40.0, 'p2 [W]': 16.0, 'p3 [W]': 9.0, 'p4 [W]': 15.0, 'suma de potencias absorbidas [W]': 0.0},
        1e-9,
    ),
    'problema_de_practica_1_8': ('problema de práctica 1.8', {'|i| [μA]': 1.6, 'p [mW]': 48.0}, 1e-9),
    'problema_de_practica_1_9': (
        'problema de práctica 1.9',
        {'factura [USD]': 54.0, 'costo medio [centavos/kWh]': 13.5},
        1e-9,
    ),
    'problema_de_practica_1_10': (
        'problema de práctica 1.10',
        {'Vo [V]': 18.0, 'vC [V]': -10.0, 'v28 [V]': 28.0, 'suma de potencias absorbidas [W]': 0.0},
        1e-9,
    ),
    'propio_1_1': (
        'ejemplo propio 1.1',
        {
            'i(0) [mA]': 20.0,
            'i(0.2 s) [mA]': 20 * math.exp(-1),
            'Q [mC]': 4 * (1 - math.exp(-1)),
            'n': 4 * (1 - math.exp(-1)) * 1e-3 / 1.602e-19,
        },
        1e-9,
    ),
    'propio_1_2': (
        'ejemplo propio 1.2',
        {
            'p(0.125 s) [W]': 5 * math.sin(math.pi / 4),
            'p(0.75 s) [W]': -5.0,
            'w(0 a 0.5 s) [J]': 5 / math.pi,
            'w(0 a 1 s) [J]': 0.0,
        },
        1e-9,
    ),
    'propio_1_3': (
        'ejemplo propio 1.3',
        {'wT [J]': 12.0, 'P media [W]': 600.0, 'p max [W]': 1200.0, 'w en 3 h [kWh]': 1.8},
        1e-9,
    ),
    'propio_1_4': (
        'ejemplo propio 1.4',
        {'p1 [W]': -60.0, 'p2 [W]': 40.0, 'p3 [W]': -20.0, 'p4 [W]': 40.0, 'i4 [A]': 4.0},
        1e-9,
    ),
    'propio_1_5': (
        'ejemplo propio 1.5',
        {'factura [USD]': 66.6, 'costo medio [USD/kWh]': 66.6 / 520, 'costo del kWh 521 [USD]': 0.08},
        1e-9,
    ),
}


def clave_del_inventario(archivo):
    """'problema_de_practica_1_7' da 'práctica 1.7'; 'propio_1_3' da 'propio 1.3'."""
    clase = 'práctica' if archivo.startswith('problema_de_practica_') else 'propio'
    capitulo, numero = archivo.rsplit('_', 2)[-2:]
    return f'{clase} {capitulo}.{numero}'


CON_SPICE = [a for a in ESPERADO if INVENTARIO[clave_del_inventario(a)]['spice']]


def test_cada_item_del_inventario_tiene_su_archivo():
    items = {k for k in INVENTARIO if k.split()[0] in ('práctica', 'propio')}
    assert items == {clave_del_inventario(a) for a in ESPERADO}


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_tiene_sus_archivos_y_su_caja(archivo):
    titulo = ESPERADO[archivo][0]
    extensiones = ('py', 'm', 'cir') if archivo in CON_SPICE else ('py', 'm')
    for extension in extensiones:
        assert (HERE / f'{archivo}.{extension}').exists(), extension
    if archivo not in CON_SPICE:
        assert not (HERE / f'{archivo}.cir').exists(), 'un .cir sin spice en el inventario'
    assert f'??? example "Código del {titulo}"' in APUNTES.read_text(encoding='utf-8')


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_python(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.python(HERE / f'{archivo}.py', esperado, rel=rel)


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_octave(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.octave(HERE / f'{archivo}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('archivo', CON_SPICE)
def test_spice(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.spice(HERE / f'{archivo}.cir', esperado, rel=max(rel, 1e-6))
