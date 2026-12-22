"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 2.

Cada uno tiene su .py y su .m, un .cir si su veredicto del inventario dice que ngspice lo calcula, y su caja en los
apuntes; las versiones se comparan con la respuesta del libro (problemas de práctica) o con el resultado de los
apuntes (ejemplos propios).
"""

import json
import pathlib

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap02'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap02-leyes-basicas.md'
INVENTARIO = json.loads((HERE / 'inventario.json').read_text(encoding='utf-8'))

_R_CAL = 220**2 / 1500  # Ω, calentador del ejemplo propio 2.1
_R_CABLE = 1.72e-8 * 50 / 1.5e-6  # Ω, alargue de ida y vuelta
_I_CAL = 220 / (_R_CAL + _R_CABLE)  # A, la serie
_I_ALIM = 220 / (48.4 + 1)  # A, diez lámparas de 484 Ω tras 1 Ω (ejemplo propio 2.7)
_V_LAMP = _I_ALIM * 48.4
_I_SERIE = 220 / 4841  # A, las diez en serie con el alimentador

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_2_1': ('problema de práctica 2.1', {'i [A]': 110 / 12, 'p [W]': 110**2 / 12}, 1e-9),
    'problema_de_practica_2_2': (
        'problema de práctica 2.2',
        {'v [V]': 20.0, 'G [μS]': 100.0, 'p [mW]': 40.0},
        1e-9,
    ),
    'problema_de_practica_2_3': ('problema de práctica 2.3', {'amplitud de i [mA]': 2.0, 'R [kΩ]': 5.0}, 1e-9),
    'problema_de_practica_2_4': (
        'problema de práctica 2.4',
        {
            'ramas': 5,
            'nodos': 3,
            'lazos independientes': 3,
            'en paralelo': 'resistor de 1 Ω y resistor de 2 Ω; fuente de 10 V y resistor de 4 Ω',
        },
        1e-9,
    ),
    'problema_de_practica_2_5': ('problema de práctica 2.5', {'i [A]': 3.0, 'v1 [V]': 12.0, 'v2 [V]': -6.0}, 1e-9),
    'problema_de_practica_2_6': ('problema de práctica 2.6', {'i [A]': 1.0, 'vx [V]': 10.0, 'vo [V]': -5.0}, 1e-9),
    'problema_de_practica_2_7': ('problema de práctica 2.7', {'vo [V]': 8.0, 'io [A]': 4.0}, 1e-9),
    'problema_de_practica_2_8': (
        'problema de práctica 2.8',
        {'v1 [V]': 3.0, 'v2 [V]': 2.0, 'v3 [V]': 5.0, 'i1 [A]': 1.5, 'i2 [A]': 0.25, 'i3 [A]': 1.25},
        1e-9,
    ),
    'problema_de_practica_2_9': ('problema de práctica 2.9', {'Req [Ω]': 6.0}, 1e-9),
    'problema_de_practica_2_10': ('problema de práctica 2.10', {'Rab [Ω]': 11.0}, 1e-9),
    'problema_de_practica_2_11': ('problema de práctica 2.11', {'Geq [S]': 4.0}, 1e-9),
    'problema_de_practica_2_12': (
        'problema de práctica 2.12',
        {
            'v1 [V]': 5.0,
            'i1 [mA]': 5 / 12 * 1e3,
            'p1 [W]': 25 / 12,
            'v2 [V]': 10.0,
            'i2 [mA]': 250.0,
            'p2 [W]': 2.5,
        },
        1e-9,
    ),
    'problema_de_practica_2_13': (
        'problema de práctica 2.13',
        {
            'a) v1 [V]': 15.0,
            'a) v2 [V]': 20.0,
            'b) p 3 kΩ [mW]': 75.0,
            'b) p 20 kΩ [mW]': 20.0,
            'c) p fuente [mW]': 200.0,
        },
        1e-9,
    ),
    'problema_de_practica_2_14': (
        'problema de práctica 2.14',
        {'Ra [Ω]': 140.0, 'Rb [Ω]': 70.0, 'Rc [Ω]': 35.0},
        1e-9,
    ),
    'problema_de_practica_2_15': ('problema de práctica 2.15', {'Rab [Ω]': 40.0, 'i [A]': 2.5}, 1e-9),
    'problema_de_practica_2_16': (
        'problema de práctica 2.16',
        {'i paralelo [A]': 4 / 11, 'i serie [A]': 40 / 11, 'R paralelo [Ω]': 302.5, 'R serie [Ω]': 3.025},
        1e-9,
    ),
    'problema_de_practica_2_17': (
        'problema de práctica 2.17',
        {'a) Rn 1 A [Ω]': 0.05 / 0.999, 'b) Rn 100 mA [Ω]': 0.05 / 0.099, 'c) Rn 10 mA [Ω]': 0.05 / 0.009},
        1e-9,
    ),
    'propio_2_1': (
        'ejemplo propio 2.1',
        {
            'R [Ω]': _R_CAL,
            'i [A]': 1500 / 220,
            'G [mS]': 1e3 / _R_CAL,
            'Rc [Ω]': _R_CABLE,
            'caída aproximada [V]': 1500 / 220 * _R_CABLE,
            'pérdida aproximada [W]': (1500 / 220) ** 2 * _R_CABLE,
            'i en serie [A]': _I_CAL,
            'pérdida en serie [W]': _I_CAL**2 * _R_CABLE,
            'v del calentador [V]': _I_CAL * _R_CAL,
            'p del calentador [W]': _I_CAL**2 * _R_CAL,
        },
        1e-9,
    ),
    'propio_2_3': (
        'ejemplo propio 2.3',
        {
            'i [A]': 2.0,
            'vR1 [V]': 4.0,
            'vdep [V]': 8.0,
            'vR2 [V]': 6.0,
            'p entregada [W]': 36.0,
            'p absorbida [W]': 36.0,
        },
        1e-9,
    ),
    'propio_2_5': (
        'ejemplo propio 2.5',
        {'Req [Ω]': 8.0, 'i [A]': 3.75, 'va [V]': 15.0, 'vb [V]': 10.0, 'iR2 [A]': 1.25, 'iR3 [A]': 2.5},
        1e-9,
    ),
    'propio_2_6': (
        'ejemplo propio 2.6',
        {'Ran [Ω]': 10.0, 'Rcn [Ω]': 6.0, 'Rdn [Ω]': 15.0, 'Rab [Ω]': 20.0, 'i [A]': 5.0, 'icd [A]': 0.75},
        1e-9,
    ),
    'propio_2_7': (
        'ejemplo propio 2.7',
        {
            'RL [Ω]': 484.0,
            'I [A]': _I_ALIM,
            'VL [V]': _V_LAMP,
            'p por lámpara [W]': _V_LAMP**2 / 484,
            'pérdida en el alimentador [W]': _I_ALIM**2 * 1.0,
            'I en serie [mA]': _I_SERIE * 1e3,
            'V por lámpara en serie [V]': _I_SERIE * 484,
            'p por lámpara en serie [W]': _I_SERIE**2 * 484,
        },
        1e-9,
    ),
    'propio_2_8': (
        'ejemplo propio 2.8',
        {
            'ramas': 6,
            'nodos': 4,
            'lazos independientes': 3,
            'lazos sin R13': 2,
            'pares en paralelo': 0,
            'pares en serie': 0,
        },
        1e-9,
    ),
}


def clave_del_inventario(archivo):
    """'problema_de_practica_2_7' da 'práctica 2.7'; 'propio_2_3' da 'propio 2.3'."""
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
