"""Pruebas de los problemas de práctica del capítulo 2: Python contra el libro, SPICE contra Python y Octave.

Los ejemplos del libro que esta página también resuelve (2.6, 2.7, 2.8, 2.12, 2.13, 2.15) viven con los demás
ejemplos del capítulo en src/course/apuntes/cap02/, y sus pruebas en
tests/course/apuntes/cap02/test_ejemplos_cap02.py.
"""

import pathlib

import practica_2_6
import practica_2_15
import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'exercises' / 'cap02'
MODULOS = [practica_2_6, practica_2_15]


# Respuestas impresas en el libro, con la tolerancia que permite el redondeo del libro.
@pytest.mark.parametrize(
    'modulo, clave, esperado, tol',
    [
        (practica_2_6, 'vx', 10.0, 1e-9),
        (practica_2_6, 'vo', -5.0, 1e-9),
        (practica_2_15, 'R_ab', 40.0, 1e-9),
        (practica_2_15, 'i', 2.5, 1e-9),
    ],
)
def test_respuesta_del_libro(modulo, clave, esperado, tol):
    assert modulo.resolver()[clave] == pytest.approx(esperado, abs=tol)


@pytest.mark.parametrize('modulo', MODULOS, ids=lambda m: m.__name__)
def test_conservacion_de_potencia(modulo):
    potencias = modulo.resolver()['potencias']
    assert sum(potencias.values()) == pytest.approx(0.0, abs=1e-9)


# La transformación delta-estrella del libro da lo mismo que el sistema completo.
def test_reduccion_coincide_con_el_sistema():
    resultado = practica_2_15.resolver()
    for clave, valor in resultado['reduccion'].items():
        assert valor == pytest.approx(resultado[clave], rel=1e-12), clave


# Qué vector de ngspice corresponde a cada resultado de Python.
SPICE = {
    practica_2_6: {'vo': 'o', 'i_V35': 'v35#branch'},
    practica_2_15: {'vt': 't', 'vc': 'c', 'vr': 'r', 'i_V': 'v1#branch'},
}


@pytest.mark.parametrize('modulo', MODULOS, ids=lambda m: m.__name__)
def test_spice_coincide_con_python(modulo, spice):
    resultado = modulo.resolver()
    vectores = spice(HERE / f'{modulo.__name__}.cir')
    for clave, vector in SPICE[modulo].items():
        assert vectores[vector] == pytest.approx(resultado[clave], rel=1e-6, abs=1e-9), (clave, vector)


@pytest.mark.parametrize('nombre', [m.__name__ for m in MODULOS])
def test_octave(nombre, octave_tests):
    octave_tests(HERE / f'{nombre}.m')
