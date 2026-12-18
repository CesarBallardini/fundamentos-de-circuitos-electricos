"""Pruebas del problema de práctica del capítulo 1: Python contra el libro, SPICE contra Python y Octave.

Los ejemplos del libro que esta página también resuelve (1.7 y 1.10) viven con los demás ejemplos del capítulo en
src/course/apuntes/cap01/, y sus pruebas en
tests/course/apuntes/cap01/test_ejemplos_cap01.py.
"""

import pathlib

import practica_1_7
import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'exercises' / 'cap01'
MODULOS = [practica_1_7]


# Respuestas impresas en el libro, con la tolerancia que permite el redondeo del libro.
@pytest.mark.parametrize(
    'modulo, clave, esperado, tol',
    [
        (practica_1_7, 'p1', -40.0, 1e-9),
        (practica_1_7, 'p2', 16.0, 1e-9),
        (practica_1_7, 'p3', 9.0, 1e-9),
        (practica_1_7, 'p4', 15.0, 1e-9),
    ],
)
def test_respuesta_del_libro(modulo, clave, esperado, tol):
    assert modulo.resolver()[clave] == pytest.approx(esperado, abs=tol)


@pytest.mark.parametrize('modulo', MODULOS, ids=lambda m: m.__name__)
def test_conservacion_de_potencia(modulo):
    potencias = modulo.resolver()['potencias']
    assert sum(potencias.values()) == pytest.approx(0.0, abs=1e-9)


# Qué vector de ngspice corresponde a cada resultado de Python.
SPICE = {
    practica_1_7: {'vl': 'l', 'vm': 'm', 'I': 'vi#branch', 'i_V': 'v2#branch', 'i_H': 'h3#branch'},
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
