"""Problema 3.18 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo de los nodos 1 y 3.

Figura 3.67: fuente de 10 V con su borne + en el nodo 3 y − en el 1; 2 Ω de 1 a 2 y de 2 a 3; 4 Ω del nodo 1 y 8 Ω
del nodo 3 a tierra; 5 A que entran al nodo 2. Supernodo 1–3 (v3 − v1 = 10) y LCK en el nodo 2.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1         v2          v3
    A = np.array([[1/2 + 1/4, -1/2 - 1/2, 1/2 + 1/8],  # supernodo 1–3
                  [-1/2,      1/2 + 1/2,  -1/2],       # nodo 2
                  [-1,        0,          1]])         # fuente: v3 − v1 = 10
    # fmt: on
    b = np.array([0, 5, 10])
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
