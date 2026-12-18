"""Problema 3.12 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente de corriente controlada.

Figura 3.61: 30 V (+ en S); 10 Ω de S a A; 2 Ω de A a tierra (Ix = vA/2); 1 Ω de A a B; una fuente controlada 4Ix
que entra a B; 5 Ω de B a tierra (Vo = vB). LCK en A y en B:
(vA − 30)/10 + vA/2 + (vA − vB)/1 = 0 y (vB − vA)/1 − 4(vA/2) + vB/5 = 0.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vA              vB
    A = np.array([[1/10 + 1/2 + 1, -1],        # nodo A
                  [-1 - 4/2,       1 + 1/5]])  # nodo B: entra 4Ix = 4vA/2
    # fmt: on
    b = np.array([30 / 10, 0])
    vA, vB = np.linalg.solve(A, b)
    return {
        'Vo [V]': vB,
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
