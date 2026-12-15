"""Problema 10.14 (Alexander y Sadiku, 3.ª ed., sección 10.2): matriz de admitancias de dos nodos.

Figura 10.63: nodos 1 y 2: entre ellos, un inductor de j4 Ω y una fuente de 20∠30° A que va de 1 hacia 2; del
nodo 1 a tierra, −j2 Ω y 10 Ω; del nodo 2 a tierra, j2 Ω y −j5 Ω.

Y·V = I con la fuente saliendo del nodo 1 (−20∠30° A) y entrando en el 2 (+20∠30° A).
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is = cmath.rect(20, math.radians(30))
    # fmt: off
    #              V1                          V2
    A = np.array([[1 / (4j) + 1 / (-2j) + 1 / 10, -1 / (4j)],                      # nodo 1
                  [-1 / (4j),                     1 / (4j) + 1 / (2j) + 1 / (-5j)]])  # nodo 2
    # fmt: on
    V1, V2 = np.linalg.solve(A, np.array([-Is, Is]))
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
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
