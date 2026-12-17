"""Problema 3.51 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.14 por lazos.

Figura 3.96, el mismo circuito del problema 3.14 (figura 3.63). Lazo superior con la fuente de 5 A (i1 = 5 A); lazo
inferior izquierdo con 40 V, 1 Ω, 2 Ω y 4 Ω; lazo inferior derecho con 4 Ω, 8 Ω y la fuente de 20 V (− arriba).
LTK en los dos lazos inferiores; vo = 4(i2 − i3).
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    i1 = 5  # la fuente de 5 A fija el lazo superior
    # fmt: off
    #              i2         i3
    A = np.array([[1 + 2 + 4, -4],      # lazo 2
                  [-4,        4 + 8]])  # lazo 3
    # fmt: on
    b = np.array([40 + 2 * i1, 20])
    i2, i3 = np.linalg.solve(A, b)
    return {
        'vo [V]': 4 * (i2 - i3),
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
