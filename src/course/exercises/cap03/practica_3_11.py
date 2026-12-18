"""Problema de práctica 3.11 (Alexander y Sadiku, 3.ª ed., sección 3.8): fuente de corriente controlada.

Circuito de la figura 3.36: rama de 2 Ω en serie con una fuente de 10 V entre el nodo L y tierra (nodo s entre
ambos), 1 Ω de L a tierra (corriente i2), 4 Ω de L al nodo R (corriente i1), fuente de 2 A de L a R, fuente
controlada de corriente i1 de R a tierra y 2 Ω de R a tierra (corriente i3).

Planteo MNA: SPICE mide una corriente con una fuente de tensión de 0 V, así que i1 pasa por Vsense, entre L y
el nodo Lx, antes del resistor de 4 Ω. Incógnitas vL, vLx, vR, vs, la corriente i10 de la fuente de 10 V y la
corriente i1 de Vsense (ambas de + a −, por dentro). La fuente controlada F1 aporta i1 a la LCK del nodo R.

Respuesta del libro: i1 = −0.4286 A, i2 = 2.286 A, i3 = 2 A.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema MNA A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              vL           vLx    vR          vs     i10   i1
    A = np.array([[1/2 + 1,     0.0,   0.0,       -1/2,   0.0,  1.0],   # nodo L: ... + i1 = −2 (salen 2 A)
                  [0.0,         1/4,  -1/4,        0.0,   0.0, -1.0],   # nodo Lx
                  [0.0,        -1/4,   1/4 + 1/2,  0.0,   0.0,  1.0],   # nodo R: F1 extrae i1, entran 2 A
                  [-1/2,        0.0,   0.0,        1/2,   1.0,  0.0],   # nodo s
                  [0.0,         0.0,   0.0,        1.0,   0.0,  0.0],   # vs = 10
                  [1.0,        -1.0,   0.0,        0.0,   0.0,  0.0]])  # Vsense: vL − vLx = 0
    # fmt: on
    b = np.array([-2.0, 0.0, 2.0, 0.0, 10.0, 0.0])
    v_l, v_lx, v_r, v_s, i10, i1 = linalg.solve(A, b)
    potencias = {
        'R 2 Ω (rama de 10 V)': (v_l - v_s) ** 2 / 2,
        'R 1 Ω': v_l**2 / 1,
        'R 4 Ω': (v_lx - v_r) ** 2 / 4,
        'R 2 Ω (derecha)': v_r**2 / 2,
        'V 10 V': v_s * i10,
        'I 2 A': (v_l - v_r) * 2,
        'F1 (i1)': v_r * i1,
    }
    return {'A': A, 'b': b, 'i1': i1, 'i2': v_l / 1, 'i3': v_r / 2, 'potencias': potencias}


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz MNA A:\n', r['A'])
    print('Vector b:', r['b'])
    for k in ('i1', 'i2', 'i3'):
        print(f'{k} = {r[k]:.4f} A')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
