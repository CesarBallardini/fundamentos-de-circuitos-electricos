"""Ejemplo 3.3 (Alexander y Sadiku, 3.ª ed., sección 3.3): análisis nodal con un supernodo.

Circuito de la figura 3.9: fuente de 2 A que entra al nodo 1, resistores de 2 Ω (nodo 1 a tierra), 10 Ω
(entre los nodos 1 y 2) y 4 Ω (nodo 2 a tierra), fuente de 7 A que sale del nodo 2 hacia tierra y fuente de
2 V entre los nodos 1 (−) y 2 (+), que forma el supernodo.

Planteo por análisis nodal modificado (MNA), el mismo que arma SPICE: incógnitas v1, v2 y la corriente iV
que circula por la fuente de 2 V desde su terminal + (nodo 2) hacia su terminal − (nodo 1), por dentro.

Respuesta del libro: v1 = −7.333 V, v2 = −5.333 V.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema MNA A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # Filas: LCK en el nodo 1, LCK en el nodo 2 (corrientes que salen = 0) y la ecuación de la fuente.
    # fmt: off
    #              v1            v2         iV
    A = np.array([[1/2 + 1/10,  -1/10,      -1.0],   # nodo 1: v1/2 + (v1 − v2)/10 − iV = 2
                  [-1/10,        1/4 + 1/10, 1.0],   # nodo 2: v2/4 + (v2 − v1)/10 + iV = −7
                  [-1.0,         1.0,        0.0]])  # fuente: v2 − v1 = 2
    # fmt: on
    b = np.array([2.0, -7.0, 2.0])
    v1, v2, i_v = linalg.solve(A, b)
    # Potencia absorbida por cada elemento (convención pasiva); la suma debe ser cero.
    potencias = {
        'R 2 Ω': v1**2 / 2,
        'R 10 Ω': (v1 - v2) ** 2 / 10,
        'R 4 Ω': v2**2 / 4,
        'I 2 A': (0.0 - v1) * 2,  # empuja 2 A de tierra al nodo 1
        'I 7 A': (v2 - 0.0) * 7,  # empuja 7 A del nodo 2 a tierra
        'V 2 V': (v2 - v1) * i_v,  # iV entra por su terminal +
    }
    return {'A': A, 'b': b, 'v1': v1, 'v2': v2, 'i_V': i_v, 'potencias': potencias}


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz MNA A:\n', r['A'])
    print('Vector b:', r['b'])
    print(f'v1 = {r["v1"]:.4f} V')
    print(f'v2 = {r["v2"]:.4f} V')
    print(f'iV = {r["i_V"]:.4f} A (por la fuente de 2 V, de + a −)')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
