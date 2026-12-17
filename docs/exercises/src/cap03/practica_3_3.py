"""Problema de práctica 3.3 (Alexander y Sadiku, 3.ª ed., sección 3.3): supernodo.

Circuito de la figura 3.11: fuente de 7 V (nodo s a tierra), 4 Ω entre s y el nodo a, fuente de 3 V entre a (−)
y b (+), 3 Ω de a a tierra (su tensión es v), 2 Ω de b a tierra (su corriente hacia abajo es i) y 6 Ω de b a
tierra.

Planteo MNA: incógnitas vs, va, vb y las corrientes i7 e i3 que circulan por las fuentes de 7 V y de 3 V desde
su terminal + hacia su terminal −, por dentro.

Respuesta del libro: v = −0.2 V, i = 1.4 A.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema MNA A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              vs     va          vb           i7    i3
    A = np.array([[1/4,  -1/4,        0.0,         1.0,  0.0],   # nodo s: (vs − va)/4 + i7 = 0
                  [-1/4,  1/4 + 1/3,  0.0,         0.0, -1.0],   # nodo a: (va − vs)/4 + va/3 − i3 = 0
                  [0.0,   0.0,        1/2 + 1/6,   0.0,  1.0],   # nodo b: vb/2 + vb/6 + i3 = 0
                  [1.0,   0.0,        0.0,         0.0,  0.0],   # fuente de 7 V: vs = 7
                  [0.0,  -1.0,        1.0,         0.0,  0.0]])  # fuente de 3 V: vb − va = 3
    # fmt: on
    b = np.array([0.0, 0.0, 0.0, 7.0, 3.0])
    vs, va, vb, i7, i3 = linalg.solve(A, b)
    potencias = {
        'R 4 Ω': (vs - va) ** 2 / 4,
        'R 3 Ω': va**2 / 3,
        'R 2 Ω': vb**2 / 2,
        'R 6 Ω': vb**2 / 6,
        'V 7 V': vs * i7,
        'V 3 V': (vb - va) * i3,
    }
    return {'A': A, 'b': b, 'v': va, 'i': vb / 2, 'va': va, 'vb': vb, 'potencias': potencias}


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz MNA A:\n', r['A'])
    print('Vector b:', r['b'])
    print(f'v = {r["v"]:.4f} V')
    print(f'i = {r["i"]:.4f} A')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
