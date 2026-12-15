"""Problema 10.86 (Alexander y Sadiku, 3.ª ed., sección 10.8): tensiones de nodo con dos fuentes.

Figura 10.128: fuente de 60∠30° V en el nodo 1; de 1 a 2 y de 2 a 3, j10 Ω; de 2 y de 3 a tierra, −j4 Ω; de 1 a 3,
8 Ω, y una fuente de 4∠0° A que entra en 3.

V1 es la propia fuente; análisis nodal en 2 y 3.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V1 = cmath.rect(60, math.radians(30))
    # fmt: off
    #              V2                                   V3
    A = np.array([[1 / (10j) + 1 / (-4j) + 1 / (10j),   -1 / (10j)],                       # nodo 2
                  [-1 / (10j),                          1 / (10j) + 1 / (-4j) + 1 / 8]])   # nodo 3
    # fmt: on
    V2, V3 = np.linalg.solve(A, np.array([V1 / (10j), V1 / 8 + 4]))
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
        'V3 [V]': V3,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
