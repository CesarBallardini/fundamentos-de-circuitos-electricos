"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 3.

Cada uno tiene su .py, su .m y su .cir, y su caja en los apuntes; las tres versiones se comparan con la respuesta del
libro (problemas de práctica) o con el resultado de los apuntes (ejemplos propios).
"""

import pathlib

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap03'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap03-metodos-de-analisis.md'

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    'problema_de_practica_3_1': ('problema de práctica 3.1', {'v1 [V]': -2.0, 'v2 [V]': -14.0}, 1e-9),
    'problema_de_practica_3_2': ('problema de práctica 3.2', {'v1 [V]': 80.0, 'v2 [V]': -64.0, 'v3 [V]': 156.0}, 1e-9),
    'problema_de_practica_3_3': ('problema de práctica 3.3', {'v [V]': -0.2, 'i [A]': 1.4}, 1e-9),
    'problema_de_practica_3_4': (
        'problema de práctica 3.4',
        {'v1 [V]': 70 / 23, 'v2 [V]': 70 / 23 - 10, 'v3 [V]': 3.5 * 70 / 23 - 10},
        1e-9,
    ),
    'problema_de_practica_3_5': ('problema de práctica 3.5', {'i1 [A]': 2 / 3, 'i2 [A]': 0.0}, 1e-9),
    'problema_de_practica_3_6': (
        'problema de práctica 3.6',
        {'i1 [A]': -90 / 28, 'i2 [A]': -270 / 28, 'i3 [A]': -5.0, 'Io [A]': -5.0},
        1e-9,
    ),
    'problema_de_practica_3_7': (
        'problema de práctica 3.7',
        {'i1 [A]': 66 / 19, 'i2 [A]': 9 / 19, 'i3 [A]': 21 / 19},
        1e-9,
    ),
    'problema_de_practica_3_8': (
        'problema de práctica 3.8',
        {'v1 [V]': 210 / 17, 'v2 [V]': 465 / 17, 'v3 [V]': 180 / 17, 'v4 [V]': 128 / 17},
        1e-9,
    ),
    'problema_de_practica_3_9': (
        'problema de práctica 3.9',
        {
            'i1 [A]': 410 / 927,
            'i2 [A]': 2057 / 9270,
            'i3 [A]': -4847 / 27810,
            'i4 [A]': 4903 / 9270,
            'i5 [A]': -2344 / 13905,
        },
        1e-9,
    ),
    # El libro imprime V1 = 240 V: errata, ver la nota del problema en los apuntes.
    'problema_de_practica_3_10': (
        'problema de práctica 3.10',
        {'V1 [V]': -40.0, 'V2 [V]': 400 / 7, 'V3 [V]': 200.0},
        1e-9,
    ),
    'problema_de_practica_3_11': (
        'problema de práctica 3.11',
        {'i1 [A]': -3 / 7, 'i2 [A]': 16 / 7, 'i3 [A]': 2.0},
        1e-9,
    ),
    # El libro imprime VCE = 1.984 V: errata, ver la nota del problema en los apuntes.
    'problema_de_practica_3_12': (
        'problema de práctica 3.12',
        {
            'IB [μA]': 4.3 / 30.2e3 * 1e6,
            'IC [mA]': 100 * 4.3 / 30.2e3 * 1e3,
            'vo [V]': 200 * 101 * 4.3 / 30.2e3,
            'VCE [V]': 12 - 500 * 100 * 4.3 / 30.2e3 - 200 * 101 * 4.3 / 30.2e3,
        },
        1e-9,
    ),
    'problema_de_practica_3_13': (
        'problema de práctica 3.13',
        {'IB [μA]': 2.5, 'IC [μA]': 200.0, 'vo [V]': 3.0, 'Io [μA]': 150.0},
        1e-9,
    ),
    'propio_3_4': (
        'ejemplo propio 3.4',
        {'i1 [A]': 2.0, 'i2 [A]': 4.0, 'i3 [A]': 4 / 3, 'vb [V]': 32.0, 'vc [V]': 16.0, 'vd [V]': 32 / 3},
        1e-9,
    ),
    'propio_3_5': (
        'ejemplo propio 3.5',
        {
            'v1 [V]': 400 / 9,
            'v2 [V]': 320 / 9,
            'v3 [V]': 280 / 9,
            'I12 [A]': 40 / 9,
            'I13 [A]': 10 / 3,
            'I23 [A]': 8 / 9,
            'Plineas [W]': 7120 / 81,
            'v1 sin 1-3 [V]': 500 / 9,
            'v2 sin 1-3 [V]': 370 / 9,
            'v3 sin 1-3 [V]': 230 / 9,
            'I12 sin 1-3 [A]': 65 / 9,
            'I23 sin 1-3 [A]': 28 / 9,
            'Plineas sin 1-3 [W]': 12370 / 81,
        },
        1e-9,
    ),
    'propio_3_6': (
        'ejemplo propio 3.6',
        {'v1 [V]': 18.0, 'v2 [V]': 6.0, 'i1 [A]': 6.0, 'i2 [A]': 1.5, 'i3 [A]': 0.5},
        1e-9,
    ),
    'propio_3_7': (
        'ejemplo propio 3.7',
        {
            'IB [μA]': 4.3 / 201e3 * 1e6,
            'IC [mA]': 100 * 4.3 / 201e3 * 1e3,
            'IE [mA]': 101 * 4.3 / 201e3 * 1e3,
            'VB [V]': 101e3 * 4.3 / 201e3 + 0.7,
            'VE [V]': 101e3 * 4.3 / 201e3,
            'VC [V]': 12 - 2e3 * 100 * 4.3 / 201e3,
            'VCE [V]': 12 - 2e3 * 100 * 4.3 / 201e3 - 101e3 * 4.3 / 201e3,
        },
        1e-9,
    ),
}


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_tiene_sus_archivos_y_su_caja(archivo):
    titulo = ESPERADO[archivo][0]
    for extension in ('py', 'm', 'cir'):
        assert (HERE / f'{archivo}.{extension}').exists(), extension
    assert f'??? example "Código del {titulo}"' in APUNTES.read_text(encoding='utf-8')


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_python(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.python(HERE / f'{archivo}.py', esperado, rel=rel)


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_octave(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.octave(HERE / f'{archivo}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_spice(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.spice(HERE / f'{archivo}.cir', esperado, rel=max(rel, 1e-6))
