"""Problema 3.23 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo con una fuente controlada.

Figura 3.72: 30 V (+ en S); 1 Ω de S a A; 2 Ω de A a tierra (Vo = vA); 4 Ω de A a B; fuente controlada 2Vo (+ en B,
− en C); 16 Ω de C a tierra; 3 A que entran a C. LCK en A y en el supernodo B–C, con vB − vC = 2vA.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vA             vB    vC
    A = np.array([[1 + 1/2 + 1/4, -1/4, 0],     # nodo A: (vA − 30)/1 + vA/2 + (vA − vB)/4 = 0
                  [-1/4,          1/4,  1/16],  # supernodo B–C: (vB − vA)/4 + vC/16 − 3 = 0
                  [-2,            1,    -1]])   # fuente controlada: vB − vC = 2vA
    # fmt: on
    b = np.array([30, 3, 0])
    vA, vB, vC = np.linalg.solve(A, b)
    return {
        'vo [V]': vA,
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
