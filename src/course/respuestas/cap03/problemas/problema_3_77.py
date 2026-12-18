"""Problema 3.77 (Alexander y Sadiku, 3.ª ed., sección 3.8): dos nodos con una fuente controlada.

Figura 3.119: 5 A que entran a V1; 2 Ω de V1 a tierra (ix hacia abajo, ix = V1/2); 5 Ω de V1 a V2; 1 Ω de V2 a
tierra; 2 A que salen de V2; fuente controlada 2ix de V1 a V2 por arriba. En la netlist, 2ix = 2(V1/2) es una G de
1 S controlada por V1.

El enunciado pide PSpice; aquí, ngspice: la netlist es la pestaña SPICE, y Python y Octave resuelven el mismo
circuito por análisis nodal.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              V1             V2
    A = np.array([[1/2 + 1/5 + 1, -1/5],      # nodo V1: sale 2ix = V1
                  [-1/5 - 1,      1/5 + 1]])  # nodo V2: entra 2ix = V1
    # fmt: on
    b = np.array([5, -2])
    V1, V2 = np.linalg.solve(A, b)
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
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
