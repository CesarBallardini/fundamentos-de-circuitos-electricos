"""Problema 3.60 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): potencias con una fuente controlada.

Figura 3.104: fuente controlada 0.5io arriba, de izquierda a derecha; 4 Ω y 8 Ω en la fila media; 1 Ω a la
izquierda (io hacia abajo), 10 V (+ arriba) al centro y 2 Ω a la derecha. Lazos: i1 abajo a la izquierda, i2 abajo
a la derecha, i3 arriba. io = −i1 e i3 = 0.5io; LTK en los dos lazos inferiores; p = Ri².
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1     i2     i3
    A = np.array([[1 + 4, 0,     -4],  # lazo 1
                  [0,     8 + 2, -8],  # lazo 2
                  [0.5,   0,     1]])  # fuente controlada: i3 = 0.5io = −0.5 i1
    # fmt: on
    b = np.array([-10, 10, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'p 1 Ω [W]': i1**2,
        'p 4 Ω [W]': 4 * (i1 - i3) ** 2,
        'p 8 Ω [W]': 8 * (i2 - i3) ** 2,
        'p 2 Ω [W]': 2 * i2**2,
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
