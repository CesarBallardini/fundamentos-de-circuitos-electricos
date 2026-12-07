"""Pruebas de los ejercicios del capítulo 2: Python contra el libro, SPICE contra Python y los %!test de Octave."""

import pathlib

import ejemplo_2_6
import ejemplo_2_7
import ejemplo_2_8
import ejemplo_2_12
import ejemplo_2_13
import ejemplo_2_15
import practica_2_6
import practica_2_15
import pytest

HERE = pathlib.Path(__file__).resolve().parent
MODULOS = [
    ejemplo_2_6,
    practica_2_6,
    ejemplo_2_7,
    ejemplo_2_8,
    ejemplo_2_12,
    ejemplo_2_13,
    ejemplo_2_15,
    practica_2_15,
]


# Respuestas impresas en el libro, con la tolerancia que permite el redondeo del libro.
@pytest.mark.parametrize(
    'modulo, clave, esperado, tol',
    [
        (ejemplo_2_6, 'i', -8.0, 1e-9),
        (ejemplo_2_6, 'vo', 48.0, 1e-9),
        (practica_2_6, 'vx', 10.0, 1e-9),
        (practica_2_6, 'vo', -5.0, 1e-9),
        (ejemplo_2_7, 'io', 6.0, 1e-9),
        (ejemplo_2_7, 'vo', 24.0, 1e-9),
        (ejemplo_2_8, 'i1', 3.0, 1e-9),
        (ejemplo_2_8, 'i2', 2.0, 1e-9),
        (ejemplo_2_8, 'i3', 1.0, 1e-9),
        (ejemplo_2_8, 'v1', 24.0, 1e-9),
        (ejemplo_2_8, 'v2', 6.0, 1e-9),  # el libro imprime "6 A": errata de unidad
        (ejemplo_2_8, 'v3', 6.0, 1e-9),
        (ejemplo_2_12, 'vo', 4.0, 1e-9),
        (ejemplo_2_12, 'io', 4 / 3, 1e-9),
        (ejemplo_2_12, 'p3', 5.333, 1e-3),
        (ejemplo_2_13, 'vo', 180.0, 1e-9),
        (ejemplo_2_13, 'p_fuente', 5.4, 1e-9),
        (ejemplo_2_13, 'p12k', 1.2, 1e-9),
        (ejemplo_2_13, 'p6k', 0.6, 1e-9),
        (ejemplo_2_13, 'p9k', 3.6, 1e-9),
        (ejemplo_2_15, 'R_ab', 9.632, 1e-3),
        (ejemplo_2_15, 'i', 12.458, 2e-3),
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


# La reducción serie-paralelo o estrella-delta del libro da lo mismo que el sistema completo.
@pytest.mark.parametrize('modulo', [ejemplo_2_12, ejemplo_2_13, ejemplo_2_15, practica_2_15], ids=lambda m: m.__name__)
def test_reduccion_coincide_con_el_sistema(modulo):
    resultado = modulo.resolver()
    for clave, valor in resultado['reduccion'].items():
        assert valor == pytest.approx(resultado[clave], rel=1e-12), clave


# Qué vector de ngspice corresponde a cada resultado de Python.
SPICE = {
    ejemplo_2_6: {'vo': 'o', 'i_V12': 'v12#branch'},
    practica_2_6: {'vo': 'o', 'i_V35': 'v35#branch'},
    ejemplo_2_7: {'vo': 'a', 'io': 'vi#branch'},
    ejemplo_2_8: {'v2': 'a', 'i2': 'vi2#branch', 'i3': 'vi3#branch', 'i_V': 'v1#branch'},
    ejemplo_2_12: {'vo': 'a', 'io': 'vio#branch', 'i_V': 'v1#branch'},
    ejemplo_2_13: {'vo': 't', 'vm': 'm', 'i1': 'vi1#branch', 'i2': 'vi2#branch'},
    ejemplo_2_15: {'vc': 'c', 'vn': 'n', 'i_V': 'v1#branch'},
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
