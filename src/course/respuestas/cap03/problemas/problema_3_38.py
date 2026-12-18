"""Problema 3.38 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cuatro lazos con dos fuentes de corriente.

Figura 3.84, una grilla de cuatro ventanas. Arriba: 4 Ω y 3 Ω en el borde superior, 24 V (+ arriba) a la
izquierda, 4 A hacia arriba en el centro, 1 Ω a la derecha. Fila media: 2 Ω y 2 Ω. Abajo: 1 Ω a la izquierda, 1 Ω
central con Io hacia abajo, 9 V (+ arriba) a la derecha y, en el borde inferior, 2 A hacia la derecha y 4 Ω. Lazos
horarios i1, i2 (arriba) e i3, i4 (abajo). Superlazo i1–i2 con i2 − i1 = 4; i3 = −2 por la fuente de 2 A; LTK en
i4; Io = i3 − i4.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3  i4
    A = np.array([[6,  6,  -2, -2],  # superlazo i1–i2
                  [-1, 1,  0,  0],   # fuente de 4 A: i2 − i1 = 4
                  [0,  0,  1,  0],   # fuente de 2 A: i3 = −2
                  [0,  -2, -1, 7]])  # lazo 4
    # fmt: on
    b = np.array([24, 4, -2, -9])
    i1, i2, i3, i4 = np.linalg.solve(A, b)
    return {
        'Io [A]': i3 - i4,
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
