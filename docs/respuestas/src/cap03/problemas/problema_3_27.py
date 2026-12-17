"""Problema 3.27 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): conductancias y una fuente controlada.

Figura 3.76, con conductancias en siemens: 2 A que entran a v1 y 4 A que entran a v3; 2 S de v1 y de v3 a tierra;
1 S de v1 a v2 y de v2 a v3; 4 S de v2 a tierra (io = 4v2); 4 S de v1 a v3 y una fuente controlada io de v1 a v3.
LCK en los tres nodos, con el término de la fuente controlada pasado al lado izquierdo.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1         v2         v3
    A = np.array([[2 + 1 + 4, -1 + 4,    -4],          # nodo v1: sale io = 4v2
                  [-1,        1 + 1 + 4, -1],          # nodo v2
                  [-4,        -1 - 4,    2 + 1 + 4]])  # nodo v3: entra io = 4v2
    # fmt: on
    b = np.array([2, 0, 4])
    v1, v2, v3 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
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
