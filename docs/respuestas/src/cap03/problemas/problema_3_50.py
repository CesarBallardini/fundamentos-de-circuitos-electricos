"""Problema 3.50 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.17 por lazos.

Figura 3.95, el mismo circuito del problema 3.17 (figura 3.66). Lazos: i1 con 4 Ω, 2 Ω y 10 Ω (i1 = io); i2 con
60 V, 10 Ω y la fuente 3io; i3 con 2 Ω, 8 Ω y la fuente 3io. Superlazo i2–i3 con i3 − i2 = 3io y LTK en i1.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1   i2   i3
    A = np.array([[16,  -10, -2],   # lazo 1
                  [-3,  -1,  1],    # fuente controlada: i3 − i2 = 3 i1
                  [-12, 10,  10]])  # superlazo i2–i3
    # fmt: on
    b = np.array([0, 0, 60])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'io [A]': i1,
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
