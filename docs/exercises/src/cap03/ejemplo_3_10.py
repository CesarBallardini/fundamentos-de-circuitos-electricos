"""Ejemplo 3.10 (Alexander y Sadiku, 3.ª ed., sección 3.8): tensiones de nodo con PSpice.

Circuito de la figura 3.31: fuente de 120 V en el nodo 1, 20 Ω entre 1 y 2, 30 Ω de 2 a tierra, 10 Ω entre 2 y
3, 40 Ω de 3 a tierra y una fuente de 3 A que entra al nodo 3.

Planteo MNA (lo que resuelve SPICE): incógnitas v1, v2, v3 y la corriente iV por la fuente de 120 V, de su
terminal + a su terminal −, por dentro (SPICE la llama i(v1)).

Respuesta del libro: V1 = 120 V, V2 = 81.29 V, V3 = 89.032 V.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema MNA A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              v1      v2                  v3           iV
    A = np.array([[1/20,  -1/20,               0.0,         1.0],   # nodo 1: (v1 − v2)/20 + iV = 0
                  [-1/20,  1/20 + 1/30 + 1/10, -1/10,       0.0],   # nodo 2
                  [0.0,   -1/10,               1/10 + 1/40, 0.0],   # nodo 3: ... = 3 A que entran
                  [1.0,    0.0,                0.0,         0.0]])  # fuente: v1 = 120
    # fmt: on
    b = np.array([0.0, 0.0, 3.0, 120.0])
    v1, v2, v3, i_v = linalg.solve(A, b)
    potencias = {
        'R1 20 Ω': (v1 - v2) ** 2 / 20,
        'R2 30 Ω': v2**2 / 30,
        'R3 10 Ω': (v2 - v3) ** 2 / 10,
        'R4 40 Ω': v3**2 / 40,
        'V1 120 V': v1 * i_v,
        'I1 3 A': (0.0 - v3) * 3,
    }
    return {'A': A, 'b': b, 'v1': v1, 'v2': v2, 'v3': v3, 'i_V': i_v, 'potencias': potencias}


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz MNA A:\n', r['A'])
    print('Vector b:', r['b'])
    for k in ('v1', 'v2', 'v3'):
        print(f'{k.upper()} = {r[k]:.4f} V')
    print(f'i(v1) = {r["i_V"]:.4f} A')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
