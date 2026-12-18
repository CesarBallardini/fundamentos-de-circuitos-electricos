"""Problema 3.68 (Alexander y Sadiku, 3.ª ed., sección 3.6): nodal por inspección con dos nodos.

Figura 3.112: 4 A que entran a A; 40 Ω de A a tierra; 3 A de B a A; 10 Ω de A a B; 20 Ω de B a tierra (Vo); 25 Ω de
B a C, con 24 V (+ en C). Nodal por inspección en A y B; la rama 25 Ω–24 V se toma como fuente de Norton (24/25 A
que entran a B, con 25 Ω a tierra).
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vA           vB
    A = np.array([[1/40 + 1/10, -1/10],                # nodo A
                  [-1/10,       1/10 + 1/20 + 1/25]])  # nodo B
    # fmt: on
    b = np.array([4 + 3, -3 + 24 / 25])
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
