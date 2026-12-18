"""Problema de práctica 2.15 (Alexander y Sadiku, 3.ª ed., sección 2.7): red puente con estrella-delta.

Circuito de la figura 2.54: fuente de 100 V entre a (+) y b (referencia); el resistor de 13 Ω va de a al nodo t, y
la red puente tiene t-c 24 Ω, t-r 10 Ω, c-r 20 Ω, c-b 30 Ω y r-b 50 Ω.

Planteo MNA: incógnitas va, vt, vc, vr y la corriente iV por la fuente (de + a −, por dentro); i = −iV y
Rab = 100/i. En 'reduccion', la delta t-c-r (24, 10 y 20 Ω) pasa a estrella y el resto es serie y paralelo.

Respuesta del libro: Rab = 40 Ω, i = 2.5 A.
"""

import sys

import numpy as np
from scipy import linalg


def paralelo(r1, r2):
    """Resistencia equivalente de dos resistores en paralelo."""
    return r1 * r2 / (r1 + r2)


def resolver():
    """Plantea el sistema MNA A·x = b, lo resuelve y lo compara con la transformación delta-estrella."""
    # fmt: off
    #              va      vt                      vc                     vr                     iV
    A = np.array([[1/13,  -1/13,                   0.0,                   0.0,                   1.0],   # nodo a
                  [-1/13,  1/13 + 1/24 + 1/10,    -1/24,                 -1/10,                  0.0],   # nodo t
                  [0.0,   -1/24,                   1/24 + 1/20 + 1/30,   -1/20,                  0.0],   # nodo c
                  [0.0,   -1/10,                  -1/20,                  1/10 + 1/20 + 1/50,    0.0],   # nodo r
                  [1.0,    0.0,                    0.0,                   0.0,                   0.0]])  # va = 100
    # fmt: on
    b = np.array([0.0, 0.0, 0.0, 0.0, 100.0])
    va, vt, vc, vr, i_v = linalg.solve(A, b)
    i = -i_v
    potencias = {
        'R 13 Ω': (va - vt) ** 2 / 13,
        'R t-c 24 Ω': (vt - vc) ** 2 / 24,
        'R t-r 10 Ω': (vt - vr) ** 2 / 10,
        'R c-r 20 Ω': (vc - vr) ** 2 / 20,
        'R c-b 30 Ω': vc**2 / 30,
        'R r-b 50 Ω': vr**2 / 50,
        'V 100 V': va * i_v,
    }
    # Delta t-c-r → estrella: cada rama = (producto de los dos lados que llegan al nodo) / (suma de los tres).
    suma = 24 + 10 + 20
    r_t, r_c, r_r = 24 * 10 / suma, 24 * 20 / suma, 10 * 20 / suma
    r_eq = 13 + r_t + paralelo(r_c + 30, r_r + 50)
    reduccion = {'R_ab': r_eq, 'i': 100 / r_eq}
    return {
        'A': A,
        'b': b,
        'vt': vt,
        'vc': vc,
        'vr': vr,
        'i': i,
        'i_V': i_v,
        'R_ab': 100 / i,
        'potencias': potencias,
        'reduccion': reduccion,
    }


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz MNA A:\n', r['A'])
    print('Vector b:', r['b'])
    print(f'Rab = {r["R_ab"]:.4f} Ω (delta-estrella: {r["reduccion"]["R_ab"]:.4f} Ω)')
    print(f'i   = {r["i"]:.4f} A')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
