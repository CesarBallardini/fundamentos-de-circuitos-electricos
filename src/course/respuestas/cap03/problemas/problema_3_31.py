"""Problema 3.31 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo con dos fuentes controladas.

Figura 3.80: 1 A que entra a v1; 4 Ω de v1 a tierra; fuente controlada 4Io (− en v1, + en v2); 1 Ω de v2 a tierra;
fuente controlada 2vo de v3 a v2; 1 Ω de v1 a v3 (vo = v1 − v3); 4 Ω de v3 a tierra (Io = v3/4, hacia abajo); 2 Ω
de v3 a T, con 10 V (+ en T). Supernodo v1–v2 con v2 − v1 = 4Io = v3 y LCK en v3.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1           v2 v3
    A = np.array([[1/4 + 1 - 2, 1, -1 + 2],             # supernodo v1–v2: entra 2vo = 2(v1 − v3)
                  [-1 + 2,      0, 1 + 1/4 + 1/2 - 2],  # nodo v3: sale 2vo
                  [-1,          1, -1]])                # fuente controlada: v2 − v1 = 4Io = v3
    # fmt: on
    b = np.array([1, 10 / 2, 0])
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
