"""Problema 3.52 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): superlazo y una fuente controlada.

Figura 3.97: 12 V (+ arriba) a la izquierda; 2 Ω (vo) y 4 Ω en la rama central; 8 Ω arriba a la derecha; 3 A hacia
la derecha entre los lazos de la derecha; fuente controlada 2vo (+ arriba) abajo a la derecha. Superlazo i2–i3 con
i3 − i2 = 3 y vo = 2(i1 − i2); LTK en i1.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3
    A = np.array([[6,  -2, -4],  # lazo 1
                  [0,  -1, 1],   # fuente de 3 A: i3 − i2 = 3
                  [-2, 6,  4]])  # superlazo i2–i3
    # fmt: on
    b = np.array([12, 3, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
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
