"""Problema 3.43 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos fuentes en serie y una estrella.

Figura 3.89: dos fuentes de 80 V en serie a la izquierda; 20 Ω arriba y abajo; una estrella de 20 Ω (al punto medio
de las fuentes), 30 Ω y 30 Ω; 30 Ω en el lado derecho (vab, io hacia abajo). Lazos: i1 arriba, i2 abajo, i3 en el
triángulo derecho. LTK en los tres lazos; io = i3 y vab = 30io.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1            i2            i3
    A = np.array([[20 + 20 + 30, -20,          -30],            # lazo 1
                  [-20,          20 + 20 + 30, -30],            # lazo 2
                  [-30,          -30,          30 + 30 + 30]])  # lazo 3
    # fmt: on
    b = np.array([80, 80, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'vab [V]': 30 * i3,
        'io [A]': i3,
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
