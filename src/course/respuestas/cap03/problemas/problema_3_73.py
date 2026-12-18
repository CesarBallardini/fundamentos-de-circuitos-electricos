"""Problema 3.73 (Alexander y Sadiku, 3.ª ed., sección 3.6): lazos por inspección, grilla de 2 × 2.

Figura 3.117, una grilla de 2 × 2 lazos. Arriba, 2 Ω y 5 Ω; 6 V (+ arriba) a la izquierda y 4 V (− arriba) a la
derecha; 3 Ω vertical entre i1 e i2; 4 Ω entre i1 e i3; tres verticales de 1 Ω abajo; en el borde inferior, 2 V
(+ a la izquierda) y 3 V (+ a la derecha). R por inspección (i2 e i4 no comparten resistor: su borde común es un
conductor).
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1         i2     i3         i4
    A = np.array([[2 + 3 + 4, -3,    -4,        0],       # lazo 1
                  [-3,        3 + 5, 0,         0],       # lazo 2
                  [-4,        0,     4 + 1 + 1, -1],      # lazo 3
                  [0,         0,     -1,        1 + 1]])  # lazo 4
    # fmt: on
    b = np.array([6, 4, 2, -3])
    i1, i2, i3, i4 = np.linalg.solve(A, b)
    return {
        'ecuaciones': '9i1 − 3i2 − 4i3 = 6, −3i1 + 8i2 = 4, −4i1 + 6i3 − i4 = 2, −i3 + 2i4 = −3',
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
