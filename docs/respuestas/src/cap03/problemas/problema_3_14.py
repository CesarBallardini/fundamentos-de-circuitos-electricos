"""Problema 3.14 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): dos nodos con una fuente de corriente entre ellos.

Figura 3.63: 40 V (+ en D) y 1 Ω hasta A; 5 A de A a B y 2 Ω de A a B; 4 Ω de B a tierra (vo = vB); 8 Ω de B a C,
nodo fijado en −20 V por una fuente con su borne − arriba. LCK en A y en B:
(vA − 40)/1 + 5 + (vA − vB)/2 = 0 y (vB − vA)/2 − 5 + vB/4 + (vB + 20)/8 = 0.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vA       vB
    A = np.array([[1 + 1/2, -1/2],              # nodo A
                  [-1/2,    1/2 + 1/4 + 1/8]])  # nodo B
    # fmt: on
    b = np.array([40 - 5, 5 - 20 / 8])
    vA, vB = np.linalg.solve(A, b)
    return {
        'vo [V]': vB,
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
