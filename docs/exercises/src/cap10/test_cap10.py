"""Pruebas de los ejercicios del capítulo 10: Python contra el libro, SPICE contra Python y los %!test de Octave."""

import cmath
import math
import pathlib

import ejemplo_10_1
import ejemplo_10_2
import ejemplo_10_3
import ejemplo_10_4
import practica_10_1
import practica_10_2
import practica_10_3
import practica_10_4
import pytest

HERE = pathlib.Path(__file__).resolve().parent
MODULOS = [
    ejemplo_10_1, practica_10_1, ejemplo_10_2, practica_10_2,
    ejemplo_10_3, practica_10_3, ejemplo_10_4, practica_10_4,
]  # fmt: skip


def _angulo(z, offset=0.0):
    """Ángulo en grados, llevado a (−180°, 180°] después de sumar `offset`."""
    return math.remainder(math.degrees(cmath.phase(z)) + offset, 360.0)


# Respuestas impresas en el libro: (módulo, ángulo en grados) con la tolerancia que permite su redondeo.
# En el problema de práctica 10.1 el libro da las respuestas en seno: el ángulo se compara sumando 90°.
@pytest.mark.parametrize(
    ('modulo', 'clave', 'modulo_libro', 'angulo_libro', 'offset', 'tol_mod', 'tol_ang'),
    [
        (ejemplo_10_1, 'Ix', 7.59, 108.4, 0.0, 5e-3, 0.05),
        (practica_10_1, 'V1', 11.32, 60.01, 90.0, 1e-2, 0.05),
        (practica_10_1, 'V2', 33.02, 57.12, 90.0, 1e-2, 0.05),
        (ejemplo_10_2, 'V1', 25.78, -70.48, 0.0, 5e-3, 0.01),
        (ejemplo_10_2, 'V2', 31.41, -87.18, 0.0, 5e-3, 0.01),
        (practica_10_2, 'V1', 19.36, 69.67, 0.0, 5e-3, 0.01),
        (practica_10_2, 'V2', 3.376, 165.7, 0.0, 5e-3, 0.05),
        (ejemplo_10_3, 'Io', 6.12, 144.78, 0.0, 5e-3, 0.01),
        (practica_10_3, 'Io', 1.194, 65.45, 0.0, 5e-4, 0.01),
        (ejemplo_10_4, 'Vo', 9.756, 222.32 - 360.0, 0.0, 5e-3, 0.02),
        (practica_10_4, 'Io', 5.075, 5.943, 0.0, 5e-4, 0.01),
    ],
)
def test_respuesta_del_libro(modulo, clave, modulo_libro, angulo_libro, offset, tol_mod, tol_ang):
    z = modulo.resolver()[clave]
    assert abs(z) == pytest.approx(modulo_libro, abs=tol_mod)
    assert _angulo(z, offset) == pytest.approx(angulo_libro, abs=tol_ang)


def test_ejemplo_10_4_coincide_con_matlab_del_libro():
    # La sesión de MATLAB del libro imprime Vo = −7.2138 − 6.5655i.
    assert ejemplo_10_4.resolver()['Vo'] == pytest.approx(-7.2138 - 6.5655j, abs=1e-4)


@pytest.mark.parametrize('modulo', MODULOS, ids=lambda m: m.__name__)
def test_conservacion_de_potencia_compleja(modulo):
    potencias = modulo.resolver()['potencias']
    assert abs(sum(potencias.values())) == pytest.approx(0.0, abs=1e-9)


# Qué vector de ngspice corresponde a cada resultado de Python, y con qué signo.
SPICE = {
    ejemplo_10_1: {'V1': ('1', 1), 'V2': ('2', 1), 'Ix': ('vix#branch', 1)},
    practica_10_1: {'V1': ('1', 1), 'V2': ('2', 1), 'V3': ('3', 1)},
    ejemplo_10_2: {'V1': ('1', 1), 'V2': ('2', 1)},
    practica_10_2: {'V1': ('1', 1), 'V2': ('2', 1)},
    ejemplo_10_3: {'Io': ('v1#branch', -1)},
    practica_10_3: {'Io': ('vio#branch', 1)},
    ejemplo_10_4: {'Vo': ('mm', 1), 'V_MR': ('mr', 1), 'V_T': ('t', 1)},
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
