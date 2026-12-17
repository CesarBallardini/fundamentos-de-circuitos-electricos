"""Problema 3.20 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo con los tres nodos.

Figura 3.69: 12 V (+ en v1, − en v3); fuente controlada 2i (+ en v1, − en v2); 2 Ω de v2 a v3; 4 Ω de v1, 1 Ω de
v2 y 4 Ω de v3 a tierra (i baja por este último, i = v3/4). Las dos fuentes unen los tres nodos en un solo
supernodo: v1/4 + v2/1 + v3/4 = 0, con v1 − v3 = 12 y v1 − v2 = 2(v3/4).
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
