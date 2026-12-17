"""Problema 3.45 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): superlazo con una fuente de 4 A.

Figura 3.91: 4 Ω y 8 Ω arriba con 4 A hacia arriba entre ellos; 2 Ω y 6 Ω en la fila media; 30 V (+ arriba) a la
izquierda, con i saliendo por su borne +; 3 Ω y 1 Ω a tierra. Lazos i1, i2 arriba e i3, i4 abajo. Superlazo i1–i2
con i2 − i1 = 4 y LTK en i3 e i4; i = i3.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3  i4
    A = np.array([[6,  14, -2, -6],   # superlazo i1–i2
                  [-1, 1,  0,  0],    # fuente de 4 A: i2 − i1 = 4
                  [-2, 0,  5,  -3],   # lazo 3
                  [0,  -6, -3, 10]])  # lazo 4
    # fmt: on
    b = np.array([0, 4, 30, 0])
    i1, i2, i3, i4 = np.linalg.solve(A, b)
    return {
        'i [A]': i3,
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
