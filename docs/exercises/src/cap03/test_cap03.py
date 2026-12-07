"""Pruebas de los ejercicios del capítulo 3: Python contra el libro, SPICE contra Python y los %!test de Octave."""

import pathlib

import ejemplo_3_3
import ejemplo_3_10
import ejemplo_3_11
import practica_3_3
import practica_3_10
import practica_3_11
import pytest

HERE = pathlib.Path(__file__).resolve().parent
MODULOS = [ejemplo_3_3, practica_3_3, ejemplo_3_10, practica_3_10, ejemplo_3_11, practica_3_11]


# Respuestas impresas en el libro, con la tolerancia que permite el redondeo del libro.
@pytest.mark.parametrize(
    'modulo, clave, esperado, tol',
    [
        (ejemplo_3_3, 'v1', -7.333, 1e-3),
        (ejemplo_3_3, 'v2', -5.333, 1e-3),
        (practica_3_3, 'v', -0.2, 1e-9),
        (practica_3_3, 'i', 1.4, 1e-9),
        (ejemplo_3_10, 'v1', 120.0, 1e-9),
        (ejemplo_3_10, 'v2', 81.29, 1e-3),
        (ejemplo_3_10, 'v3', 89.032, 1e-3),
        (practica_3_10, 'v1', -40.0, 1e-9),  # el libro imprime 240 V: errata, ver el módulo
        (practica_3_10, 'v2', 57.14, 1e-2),
        (practica_3_10, 'v3', 200.0, 1e-9),
        (ejemplo_3_11, 'i1', 1.333, 1e-3),
        (ejemplo_3_11, 'i2', 1.333, 1e-3),
        (ejemplo_3_11, 'i3', 2.67, 5e-3),
        (practica_3_11, 'i1', -0.4286, 1e-4),
        (practica_3_11, 'i2', 2.286, 1e-3),
        (practica_3_11, 'i3', 2.0, 1e-9),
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
    ejemplo_3_3: {'v1': '1', 'v2': '2', 'i_V': 'v1#branch'},
    practica_3_3: {'v': 'a', 'i': 'vi#branch'},
    ejemplo_3_10: {'v1': '1', 'v2': '2', 'v3': '3', 'i_V': 'v1#branch'},
    practica_3_10: {'v1': '1', 'v2': '2', 'v3': '3', 'i_V': 'v1#branch'},
    ejemplo_3_11: {'i1': 'vi1#branch', 'i2': 'vi2#branch', 'i3': 'vi3#branch', 'vo': 'b'},
    practica_3_11: {'i1': 'vs#branch', 'i2': 'vi2#branch', 'i3': 'vi3#branch'},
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
