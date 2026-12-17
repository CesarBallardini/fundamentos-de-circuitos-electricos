"""Problema 3.76 (Alexander y Sadiku, 3.ª ed., sección 3.8): el circuito del 3.27 en ngspice.

El circuito del problema 3.27 (figura 3.76), con las conductancias pasadas a resistencias 1/G en la netlist. La
fuente io = 4v2 es una G de ngspice (fuente de corriente controlada por tensión).

El enunciado pide PSpice; aquí, ngspice: la netlist es la pestaña SPICE, y Python y Octave resuelven el mismo
circuito por análisis nodal.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1         v2         v3
    A = np.array([[2 + 1 + 4, -1 + 4,    -4],          # nodo v1: sale io = 4v2
                  [-1,        1 + 1 + 4, -1],          # nodo v2
                  [-4,        -1 - 4,    2 + 1 + 4]])  # nodo v3: entra io = 4v2
    # fmt: on
    b = np.array([2, 0, 4])
    v1, v2, v3 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
