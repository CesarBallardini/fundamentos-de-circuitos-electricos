"""Problema 3.78 (Alexander y Sadiku, 3.ª ed., sección 3.8): el circuito del 3.20 en ngspice.

El circuito del problema 3.20 (figura 3.69). En la netlist, 2i = 2(v3/4) es una E de ganancia 0.5 controlada por v3.
Las dos fuentes unen los tres nodos en un solo supernodo.

El enunciado pide PSpice; aquí, ngspice: la netlist es la pestaña SPICE, y Python y Octave resuelven el mismo
circuito por análisis nodal.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1   v2  v3
    A = np.array([[1/4, 1,  1/4],    # supernodo v1–v2–v3
                  [1,   0,  -1],     # fuente de 12 V: v1 − v3 = 12
                  [1,   -1, -2/4]])  # fuente controlada: v1 − v2 = 2i = 2v3/4
    # fmt: on
    b = np.array([0, 12, 0])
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
