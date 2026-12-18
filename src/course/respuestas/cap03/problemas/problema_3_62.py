"""Problema 3.62 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un superlazo con los tres lazos.

Figura 3.106, en kΩ y mA: 100 V (+ arriba), 4 kΩ, 8 kΩ y 2 kΩ arriba, 40 V (+ arriba) a la derecha; entre los lazos,
4 mA hacia arriba y la fuente controlada 2i1 hacia abajo. Los tres lazos forman un solo superlazo:
4i1 + 8i2 + 2i3 = 60, i2 − i1 = 4 e i2 − i3 = 2i1 (resistencias en kΩ, corrientes en mA).
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2 i3
    A = np.array([[4,  8, 2],    # superlazo
                  [-1, 1, 0],    # fuente de 4 mA: i2 − i1 = 4
                  [-2, 1, -1]])  # fuente controlada: i2 − i3 = 2 i1
    # fmt: on
    b = np.array([100 - 40, 4, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'i1 [mA]': i1,
        'i2 [mA]': i2,
        'i3 [mA]': i3,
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
