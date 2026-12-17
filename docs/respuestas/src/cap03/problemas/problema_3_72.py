"""Problema 3.72 (Alexander y Sadiku, 3.ª ed., sección 3.6): lazos por inspección, cuatro lazos.

Figura 3.116: 5 Ω a la izquierda; arriba, 8 V (+ a la derecha) hasta A y 4 V (+ a la derecha) de A a B; 2 Ω de A y
4 Ω de B a tierra; 1 Ω de B a C; 10 V (+ arriba) en C; 4 Ω de A a C por encima. Lazos i1, i2, i3 abajo e i4
arriba. R por inspección: en la diagonal, la suma de resistencias del lazo; fuera, menos la compartida.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1     i2     i3     i4
    A = np.array([[5 + 2, -2,    0,     0],       # lazo 1
                  [-2,    2 + 4, -4,    0],       # lazo 2
                  [0,     -4,    4 + 1, -1],      # lazo 3
                  [0,     0,     -1,    1 + 4]])  # lazo 4
    # fmt: on
    b = np.array([8, 4, -10, -4])
    i1, i2, i3, i4 = np.linalg.solve(A, b)
    return {
        'ecuaciones': '7i1 − 2i2 = 8, −2i1 + 6i2 − 4i3 = 4, −4i2 + 5i3 − i4 = −10, −i3 + 5i4 = −4',
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'i4 [A]': i4,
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
