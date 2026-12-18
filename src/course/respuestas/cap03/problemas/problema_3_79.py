"""Problema 3.79 (Alexander y Sadiku, 3.ª ed., sección 3.8): el circuito del 3.28 en ngspice.

El circuito del problema 3.28 (figura 3.77), con la referencia en el nodo central. Cada fuente queda en serie con su
resistor: vP = va − 30 y vQ = va + 45.

El enunciado pide PSpice; aquí, ngspice: la netlist es la pestaña SPICE, y Python y Octave resuelven el mismo
circuito por análisis nodal.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              va                vb               vc                vd
    A = np.array([[1/16 + 1/4 + 1/8, -1/8,            0,                -1/4],                # nodo a
                  [-1/8,             1/4 + 1/8 + 1/8, -1/4,             0],                   # nodo b
                  [0,                -1/4,            1/10 + 1/5 + 1/4, -1/10],               # nodo c
                  [-1/4,             0,               -1/10,            1/10 + 1/20 + 1/4]])  # nodo d
    # fmt: on
    b = np.array([30 / 4 - 45 / 8, 45 / 8, 0, -30 / 4])
    va, vb, vc, vd = np.linalg.solve(A, b)
    return {
        'va [V]': va,
        'vb [V]': vb,
        'vc [V]': vc,
        'vd [V]': vd,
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
