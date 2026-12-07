"""Ejemplo 3.11 (Alexander y Sadiku, 3.ª ed., sección 3.8): fuente de tensión controlada por tensión.

Circuito de las figuras 3.34 y 3.35: fuente de 24 V (nodo s), R1 = 4 Ω entre s y el nodo a, R2 = 2 Ω de a a
tierra (corriente i1 hacia abajo), R6 = 1 Ω entre a y el nodo b, R5 = 2 Ω entre a y el nodo x, la fuente
controlada E1 = 3 vo entre x (−) y b (+), R3 = 8 Ω de b a tierra (i2) y R4 = 4 Ω de b a tierra (i3, tensión vo).

Planteo MNA: incógnitas vs, va, vx, vb, la corriente iV de la fuente de 24 V y la corriente iE de E1 (ambas de
+ a −, por dentro). La fuente controlada agrega la fila vb − vx − 3·vb = 0, que hace no simétrica la matriz.

Respuesta del libro: i1 = i2 = 1.333 A, i3 = 2.67 A.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema MNA A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              vs     va                     vx     vb               iV    iE
    A = np.array([[1/4,  -1/4,                   0.0,   0.0,             1.0,  0.0],   # nodo s
                  [-1/4,  1/4 + 1/2 + 1 + 1/2,  -1/2,  -1.0,             0.0,  0.0],   # nodo a
                  [0.0,  -1/2,                   1/2,   0.0,             0.0, -1.0],   # nodo x
                  [0.0,  -1.0,                   0.0,   1 + 1/8 + 1/4,   0.0,  1.0],   # nodo b
                  [1.0,   0.0,                   0.0,   0.0,             0.0,  0.0],   # vs = 24
                  [0.0,   0.0,                  -1.0,   1.0 - 3.0,       0.0,  0.0]])  # vb − vx = 3·vo, vo = vb
    # fmt: on
    b = np.array([0.0, 0.0, 0.0, 0.0, 24.0, 0.0])
    vs, va, vx, vb, i_v, i_e = linalg.solve(A, b)
    vo = vb
    potencias = {
        'R1 4 Ω': (vs - va) ** 2 / 4,
        'R2 2 Ω': va**2 / 2,
        'R6 1 Ω': (va - vb) ** 2 / 1,
        'R5 2 Ω': (va - vx) ** 2 / 2,
        'R3 8 Ω': vb**2 / 8,
        'R4 4 Ω': vb**2 / 4,
        'V 24 V': vs * i_v,
        'E1 3vo': (vb - vx) * i_e,
    }
    return {'A': A, 'b': b, 'i1': va / 2, 'i2': vb / 8, 'i3': vb / 4, 'vo': vo, 'potencias': potencias}


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz MNA A:\n', r['A'])
    print('Vector b:', r['b'])
    for k in ('i1', 'i2', 'i3'):
        print(f'{k} = {r[k]:.4f} A')
    print(f'vo = {r["vo"]:.4f} V')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
