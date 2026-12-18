"""Problema 3.24 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): cuatro nodos y dos fuentes de corriente.

Figura 3.73: 1 Ω de A a tierra; 8 Ω de A a B (Vo, + en A); 4 A de M a A; 2 Ω de M a tierra; 4 Ω de M a B; 2 Ω de B
a tierra; 2 A de B a C; 1 Ω de C a tierra. El nodo C queda fijado por los 2 A (vC = 2 V) y no es necesario: LCK en
A, M y B; Vo = vA − vB.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vA       vM         vB
    A = np.array([[1 + 1/8, 0,         -1/8],              # nodo A: vA/1 + (vA − vB)/8 − 4 = 0
                  [0,       1/2 + 1/4, -1/4],              # nodo M: 4 + vM/2 + (vM − vB)/4 = 0
                  [-1/8,    -1/4,      1/8 + 1/4 + 1/2]])  # nodo B: ... + 2 = 0
    # fmt: on
    b = np.array([4, -4, -2])
    vA, vM, vB = np.linalg.solve(A, b)
    return {
        'Vo [V]': vA - vB,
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
