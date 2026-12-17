"""Problema 3.44 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): superlazo con una fuente de 3 A.

Figura 3.90: 6 V (+ a la izquierda) arriba, 2 Ω y 5 Ω a la izquierda, 1 Ω horizontal (io hacia la derecha), 4 Ω
vertical, 3 A hacia arriba y 12 V (+ arriba) a la derecha. Lazos: i1 arriba a la izquierda, i2 abajo a la
izquierda, i3 el de la derecha. Superlazo i2–i3 con i3 − i2 = 3 y LTK en i1; io = i2 − i1.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3
    A = np.array([[7,  -1, -4],  # lazo 1
                  [0,  -1, 1],   # fuente de 3 A: i3 − i2 = 3
                  [-5, 6,  4]])  # superlazo i2–i3
    # fmt: on
    b = np.array([-6, 3, -12])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'io [A]': i2 - i1,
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
