"""Problema 3.40 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un puente equilibrado por lazos.

Figura 3.86: 30 V y 2 kΩ alimentan un puente con 6 kΩ en las dos ramas superiores, 4 kΩ en las dos inferiores y
2 kΩ entre los nodos laterales. Lazos: i1 por la fuente, i2 en el triángulo superior, i3 en el inferior. LTK en los
tres lazos; io = i1. El puente está equilibrado (6/4 = 6/4): el 2 kΩ central no conduce.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1               i2               i3
    A = np.array([[2e3 + 6e3 + 4e3, -6e3,            -4e3],              # lazo 1
                  [-6e3,            6e3 + 6e3 + 2e3, -2e3],              # lazo 2
                  [-4e3,            -2e3,            2e3 + 4e3 + 4e3]])  # lazo 3
    # fmt: on
    b = np.array([30, 0, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'io [mA]': i1 * 1e3,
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
