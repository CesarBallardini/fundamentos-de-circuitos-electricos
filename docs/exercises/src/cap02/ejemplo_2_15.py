"""Ejemplo 2.15 (Alexander y Sadiku, 3.ª ed., sección 2.7): transformación estrella-delta.

Circuito de la figura 2.52: fuente de 120 V entre los terminales a (+) y b (referencia), y la red de resistores
a-c 12.5 Ω, a-n 10 Ω, c-n 5 Ω, c-b 15 Ω, n-b 20 Ω y a-b 30 Ω, que no se reduce sólo con serie y paralelo.

Planteo MNA de la red completa: incógnitas va, vc, vn y la corriente iV por la fuente (de + a −, por dentro), así
que i = −iV y Rab = 120/i. La transformación del libro (la estrella de 10, 20 y 5 Ω en n pasa a delta) se calcula
aparte, en 'reduccion', y las pruebas exigen que coincida con el MNA.

Respuesta del libro: Rab = 9.632 Ω, i = 12.458 A (con la comprobación delta-estrella, 9.631 Ω y 12.46 A).
"""

import sys

import numpy as np
from scipy import linalg


def paralelo(r1, r2):
    """Resistencia equivalente de dos resistores en paralelo."""
    return r1 * r2 / (r1 + r2)


def resolver():
    """Arma el sistema MNA A·x = b, lo resuelve y lo compara con la transformación estrella-delta."""
    # fmt: off
    #              va                        vc                     vn                   iV
    A = np.array([[1/12.5 + 1/10 + 1/30,    -1/12.5,               -1/10,               1.0],   # nodo a
                  [-1/12.5,                  1/12.5 + 1/5 + 1/15,  -1/5,                0.0],   # nodo c
                  [-1/10,                   -1/5,                   1/10 + 1/5 + 1/20,  0.0],   # nodo n
                  [1.0,                      0.0,                   0.0,                0.0]])  # fuente: va = 120
    # fmt: on
    b = np.array([0.0, 0.0, 0.0, 120.0])
    va, vc, vn, i_v = linalg.solve(A, b)
    i = -i_v
    potencias = {
        'R a-c 12.5 Ω': (va - vc) ** 2 / 12.5,
        'R a-n 10 Ω': (va - vn) ** 2 / 10,
        'R c-n 5 Ω': (vc - vn) ** 2 / 5,
        'R c-b 15 Ω': vc**2 / 15,
        'R n-b 20 Ω': vn**2 / 20,
        'R a-b 30 Ω': va**2 / 30,
        'V 120 V': va * i_v,
    }
    # Estrella en n (10 Ω a a, 20 Ω a b, 5 Ω a c) → delta: cada lado = (suma de productos) / (rama opuesta).
    suma = 10 * 20 + 20 * 5 + 5 * 10
    r_ab, r_ac, r_cb = suma / 5, suma / 20, suma / 10  # 70, 17.5 y 35 Ω
    r_eq = paralelo(paralelo(12.5, r_ac) + paralelo(15, r_cb), paralelo(30, r_ab))
    reduccion = {'R_ab': r_eq, 'i': 120 / r_eq}
    return {
        'A': A,
        'b': b,
        'vc': vc,
        'vn': vn,
        'i': i,
        'i_V': i_v,
        'R_ab': 120 / i,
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
    print(f'Rab = {r["R_ab"]:.4f} Ω (estrella-delta: {r["reduccion"]["R_ab"]:.4f} Ω)')
    print(f'i   = {r["i"]:.4f} A')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
