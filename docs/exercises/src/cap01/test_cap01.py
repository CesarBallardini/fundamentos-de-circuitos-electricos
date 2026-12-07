"""Pruebas de los ejercicios del capítulo 1: Python contra el libro, SPICE contra Python y los %!test de Octave."""

import pathlib

import ejemplo_1_7
import ejemplo_1_10
import practica_1_7
import pytest

HERE = pathlib.Path(__file__).resolve().parent
MODULOS = [ejemplo_1_7, practica_1_7, ejemplo_1_10]


# Respuestas impresas en el libro, con la tolerancia que permite el redondeo del libro.
@pytest.mark.parametrize(
    'modulo, clave, esperado, tol',
    [
        (ejemplo_1_7, 'p1', -100.0, 1e-9),
        (ejemplo_1_7, 'p2', 60.0, 1e-9),
        (ejemplo_1_7, 'p3', 48.0, 1e-9),
        (ejemplo_1_7, 'p4', -8.0, 1e-9),
        (practica_1_7, 'p1', -40.0, 1e-9),
        (practica_1_7, 'p2', 16.0, 1e-9),
        (practica_1_7, 'p3', 9.0, 1e-9),
        (practica_1_7, 'p4', 15.0, 1e-9),
        (ejemplo_1_10, 'i8', 0.25, 1e-9),
        (ejemplo_1_10, 'v1', 2.0, 1e-9),
        (ejemplo_1_10, 'i1', -1.5, 1e-9),
        (ejemplo_1_10, 'i3', 1.25, 1e-9),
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
    ejemplo_1_7: {'va': 'a', 'vb': 'b', 'I': 'vi#branch', 'i_V': 'v1#branch'},
    practica_1_7: {'vl': 'l', 'vm': 'm', 'I': 'vi#branch', 'i_V': 'v2#branch', 'i_H': 'h3#branch'},
    ejemplo_1_10: {'v1': '1', 'i8': 'vi#branch', 'i_V5': 'v5#branch', 'i_V3': 'v3#branch'},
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
