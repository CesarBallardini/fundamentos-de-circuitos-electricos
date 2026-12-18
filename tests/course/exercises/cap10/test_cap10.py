"""Pruebas de los problemas de práctica del capítulo 10: Python contra el libro, SPICE contra Python, %!test de Octave.

Los ejemplos del libro que esta página también resuelve (10.1 a 10.4) viven con los demás ejemplos del capítulo en
src/course/apuntes/cap10/, y sus pruebas en
tests/course/apuntes/cap10/test_ejemplos_cap10.py.
"""

import cmath
import math
import pathlib

import practica_10_1
import practica_10_2
import practica_10_3
import practica_10_4
import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'exercises' / 'cap10'
MODULOS = [practica_10_1, practica_10_2, practica_10_3, practica_10_4]


def _angulo(z, offset=0.0):
    """Ángulo en grados, llevado a (−180°, 180°] después de sumar `offset`."""
    return math.remainder(math.degrees(cmath.phase(z)) + offset, 360.0)


# Respuestas impresas en el libro: (módulo, ángulo en grados) con la tolerancia que permite su redondeo.
# En el problema de práctica 10.1 el libro da las respuestas en seno: el ángulo se compara sumando 90°.
@pytest.mark.parametrize(
    ('modulo', 'clave', 'modulo_libro', 'angulo_libro', 'offset', 'tol_mod', 'tol_ang'),
    [
        (practica_10_1, 'V1', 11.32, 60.01, 90.0, 1e-2, 0.05),
        (practica_10_1, 'V2', 33.02, 57.12, 90.0, 1e-2, 0.05),
        (practica_10_2, 'V1', 19.36, 69.67, 0.0, 5e-3, 0.01),
        (practica_10_2, 'V2', 3.376, 165.7, 0.0, 5e-3, 0.05),
        (practica_10_3, 'Io', 1.194, 65.45, 0.0, 5e-4, 0.01),
        (practica_10_4, 'Io', 5.075, 5.943, 0.0, 5e-4, 0.01),
    ],
)
def test_respuesta_del_libro(modulo, clave, modulo_libro, angulo_libro, offset, tol_mod, tol_ang):
    z = modulo.resolver()[clave]
    assert abs(z) == pytest.approx(modulo_libro, abs=tol_mod)
    assert _angulo(z, offset) == pytest.approx(angulo_libro, abs=tol_ang)


@pytest.mark.parametrize('modulo', MODULOS, ids=lambda m: m.__name__)
def test_conservacion_de_potencia_compleja(modulo):
    potencias = modulo.resolver()['potencias']
    assert abs(sum(potencias.values())) == pytest.approx(0.0, abs=1e-9)


# Qué vector de ngspice corresponde a cada resultado de Python, y con qué signo.
SPICE = {
    practica_10_1: {'V1': ('1', 1), 'V2': ('2', 1), 'V3': ('3', 1)},
    practica_10_2: {'V1': ('1', 1), 'V2': ('2', 1)},
    practica_10_3: {'Io': ('vio#branch', 1)},
    practica_10_4: {'Io': ('vio#branch', 1), 'V_L': ('l', 1), 'V_R': ('r', 1)},
}


@pytest.mark.parametrize('modulo', MODULOS, ids=lambda m: m.__name__)
def test_spice_coincide_con_python(modulo, spice):
    resultado = modulo.resolver()
    vectores = spice(HERE / f'{modulo.__name__}.cir')
    for clave, (vector, signo) in SPICE[modulo].items():
        assert signo * vectores[vector] == pytest.approx(resultado[clave], rel=1e-6, abs=1e-9), (clave, vector)


@pytest.mark.parametrize('nombre', [m.__name__ for m in MODULOS])
def test_octave(nombre, octave_tests):
    octave_tests(HERE / f'{nombre}.m')
