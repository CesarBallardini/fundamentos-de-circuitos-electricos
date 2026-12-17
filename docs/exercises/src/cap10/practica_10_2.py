"""Problema de práctica 10.2 (Alexander y Sadiku, 3.ª ed., sección 10.2): supernodo en ca.

Circuito de la figura 10.6 (dado con impedancias): fuente de 15∠0° V (nodo s), 4 Ω entre s y el nodo 1, j4 Ω del
nodo 1 a tierra, fuente de 20∠60° V entre los nodos 1 (+) y 2 (−), −j1 Ω y 2 Ω del nodo 2 a tierra.

Planteo MNA: incógnitas Vs, V1, V2 y las corrientes I15 e I20 de las fuentes (de + a −, por dentro).

Respuesta del libro: V1 = 19.36∠69.67° V, V2 = 3.376∠165.7° V.
"""

import sys

import numpy as np
from scipy import linalg


def fasor(z):
    """Texto 'módulo∠ángulo°' de un número complejo."""
    return f'{abs(z):.4f}∠{np.degrees(np.angle(z)):.2f}°'


def resolver():
    """Plantea el sistema MNA A·x = b, lo resuelve y calcula la potencia compleja absorbida por cada elemento."""
    y_4 = 1 / 4
    y_l = 1 / 4j
    y_c = 1 / (-1j)
    y_2 = 1 / 2
    e = 20 * np.exp(1j * np.radians(60))
    # fmt: off
    #              Vs    V1          V2          I15  I20
    A = np.array([[y_4, -y_4,        0,          1,   0],   # nodo s
                  [-y_4, y_4 + y_l,  0,          0,   1],   # nodo 1
                  [0,    0,          y_c + y_2,  0,  -1],   # nodo 2
                  [1,    0,          0,          0,   0],   # fuente de 15 V: Vs = 15
                  [0,    1,         -1,          0,   0]],  # fuente de 20∠60°: V1 − V2
                 dtype=complex)
    # fmt: on
    b = np.array([0, 0, 0, 15, e], dtype=complex)
    vs, v1, v2, i15, i20 = linalg.solve(A, b)
    potencias = {
        '4 Ω': 0.5 * (vs - v1) * np.conj(y_4 * (vs - v1)),
        'j4 Ω': 0.5 * v1 * np.conj(y_l * v1),
        '−j1 Ω': 0.5 * v2 * np.conj(y_c * v2),
        '2 Ω': 0.5 * v2 * np.conj(y_2 * v2),
        'V 15∠0°': 0.5 * vs * np.conj(i15),
        'V 20∠60°': 0.5 * (v1 - v2) * np.conj(i20),
    }
    return {'A': A, 'b': b, 'V1': v1, 'V2': v2, 'potencias': potencias}


def main():
    """Imprime los fasores y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    print(f'V1 = {fasor(r["V1"])} V')
    print(f'V2 = {fasor(r["V2"])} V')
    for nombre, s in r['potencias'].items():
        print(f'  S({nombre}) = {s.real:9.4f} {s.imag:+9.4f}j VA')
    print(f'Suma de potencias complejas absorbidas: {abs(sum(r["potencias"].values())):.2e} VA')


if __name__ == '__main__':
    main()
