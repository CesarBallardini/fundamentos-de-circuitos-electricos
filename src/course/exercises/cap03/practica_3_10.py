"""Problema de práctica 3.10 (Alexander y Sadiku, 3.ª ed., sección 3.8): tensiones de nodo con PSpice.

Circuito de la figura 3.33: fuente de 2 A del nodo 1 al nodo 2, 30 Ω y 60 Ω del nodo 1 a tierra, 50 Ω y 25 Ω
del nodo 2 a tierra, 100 Ω entre 2 y 3, y una fuente de 200 V en el nodo 3.

Planteo MNA: incógnitas v1, v2, v3 y la corriente iV por la fuente de 200 V (de + a −, por dentro).

Respuesta impresa en la edición en español: V1 = 240 V, V2 = 57.14 V, V3 = 200 V. Con el circuito de la figura,
la LCK en el nodo 1 da V1/30 + V1/60 + 2 = 0, es decir V1 = −40 V: el "240" es una errata (el signo menos
se imprimió como un 2). V2 y V3 coinciden con el libro.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema MNA A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              v1           v2                   v3      iV
    A = np.array([[1/30 + 1/60, 0.0,                 0.0,    0.0],   # nodo 1: ... = −2 A (salen por la fuente)
                  [0.0,         1/50 + 1/25 + 1/100, -1/100, 0.0],   # nodo 2: ... = +2 A (entran)
                  [0.0,         -1/100,              1/100,  1.0],   # nodo 3
                  [0.0,         0.0,                 1.0,    0.0]])  # fuente: v3 = 200
    # fmt: on
    b = np.array([-2.0, 2.0, 0.0, 200.0])
    v1, v2, v3, i_v = linalg.solve(A, b)
    potencias = {
        'R 30 Ω': v1**2 / 30,
        'R 60 Ω': v1**2 / 60,
        'R 50 Ω': v2**2 / 50,
        'R 25 Ω': v2**2 / 25,
        'R 100 Ω': (v2 - v3) ** 2 / 100,
        'I 2 A': (v1 - v2) * 2,  # la corriente entra a la fuente por el nodo 1
        'V 200 V': v3 * i_v,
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
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
