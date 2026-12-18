"""Problema 3.53 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cinco lazos en kΩ y mA.

Figura 3.98, en kΩ y mA, con cinco lazos horarios. I1: 12 V, 1 kΩ, 3 kΩ; I2: 4 kΩ y 3 kΩ; I3: 6 kΩ, 8 kΩ vertical,
1 kΩ; I4: 8 kΩ, la fuente de 3 mA (hacia arriba en el borde derecho), 4 kΩ y 8 kΩ vertical; I5: 2 kΩ, 8 kΩ, 6 kΩ.
I4 = −3 mA por la fuente del borde; LTK en los otros cuatro lazos (resistencias en kΩ, corrientes en mA).
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              I1  I2  I3  I4  I5
    A = np.array([[4,  -3, -1, 0,  0],    # lazo 1
                  [-3, 7,  0,  -4, 0],    # lazo 2
                  [-1, 0,  15, -8, -6],   # lazo 3
                  [0,  0,  0,  1,  0],    # fuente de 3 mA: I4 = −3
                  [0,  0,  -6, -8, 16]])  # lazo 5
    # fmt: on
    b = np.array([12, 0, 0, -3, 0])
    I1, I2, I3, I4, I5 = np.linalg.solve(A, b)
    return {
        'I1 [mA]': I1,
        'I2 [mA]': I2,
        'I3 [mA]': I3,
        'I4 [mA]': I4,
        'I5 [mA]': I5,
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
