"""Problema 3.54 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): tres lazos en kΩ y mA.

Figura 3.99, en kΩ y mA: 12 V (+ arriba) a la izquierda; tres resistores de 1 kΩ arriba; 1 kΩ con 10 V (+ arriba)
entre los lazos 1 y 2; 1 kΩ entre los lazos 2 y 3; 12 V con el borne − arriba a la derecha. LTK en los tres lazos.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3
    A = np.array([[2,  -1, 0],   # lazo 1: 12 − 10
                  [-1, 3,  -1],  # lazo 2
                  [0,  -1, 2]])  # lazo 3
    # fmt: on
    b = np.array([2, 10, 12])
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
