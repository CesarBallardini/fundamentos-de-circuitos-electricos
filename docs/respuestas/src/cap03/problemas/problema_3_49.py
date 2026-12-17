"""Problema 3.49 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): superlazo con una fuente controlada.

Figura 3.94: 3 Ω arriba; 1 Ω y 2 Ω en la fila media con el nodo vo entre ellos; 2 Ω a la izquierda (io hacia abajo);
fuente controlada 2io que entra a vo desde tierra; 16 V (+ arriba) a la derecha. Superlazo de los dos lazos
inferiores con i2 − i1 = 2io e io = −i1; LTK en el lazo superior.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3
    A = np.array([[1,  1,  0],   # fuente controlada: i2 − i1 = 2io = −2 i1
                  [3,  2,  -3],  # superlazo de los lazos inferiores
                  [-1, -2, 6]])  # lazo superior
    # fmt: on
    b = np.array([0, -16, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'vo [V]': 16 + 2 * (i2 - i3),
        'io [A]': -i1,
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
