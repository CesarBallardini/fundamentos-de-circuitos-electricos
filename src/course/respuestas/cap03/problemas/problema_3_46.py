"""Problema 3.46 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos lazos con una fuente controlada por tensión.

Figura 3.92: 12 V (+ arriba), 3 Ω (vo), 8 Ω central, 6 Ω y la fuente controlada 2vo (+ arriba). LTK con vo = 3i1:
11i1 − 8i2 = 12 y −2i1 + 14i2 = 0.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1        i2
    A = np.array([[3 + 8,    -8],      # lazo 1
                  [-8 + 2*3, 8 + 6]])  # lazo 2: 2vo = 6 i1
    # fmt: on
    b = np.array([12, 0])
    i1, i2 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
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
