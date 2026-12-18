"""Problema 3.71 (Alexander y Sadiku, 3.ª ed., sección 3.6): lazos por inspección, tres lazos.

Figura 3.115: 10 V (+ arriba) a la izquierda; en la rama central, 5 Ω arriba y 4 Ω abajo; 1 Ω horizontal del centro
a la derecha; 3 Ω arriba a la derecha y 2 Ω con 5 V (+ arriba) abajo a la derecha. Lazos i1 (izquierda), i2 (abajo
a la derecha), i3 (arriba a la derecha). R por inspección y las tensiones de fuente de cada lazo.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1     i2         i3
    A = np.array([[5 + 4, -4,        -5],          # lazo 1
                  [-4,    4 + 1 + 2, -1],          # lazo 2
                  [-5,    -1,        5 + 1 + 3]])  # lazo 3
    # fmt: on
    b = np.array([10, -5, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'ecuaciones': '9i1 − 4i2 − 5i3 = 10, −4i1 + 7i2 − i3 = −5, −5i1 − i2 + 9i3 = 0',
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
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
