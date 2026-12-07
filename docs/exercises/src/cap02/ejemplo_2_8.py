"""Ejemplo 2.8 (Alexander y Sadiku, 3.ª ed., sección 2.4): ley de Ohm y leyes de Kirchhoff.

Circuito de la figura 2.27: fuente de 30 V (+ arriba), resistor de 8 Ω hasta el nodo a (corriente i1) y, de a a la
referencia, los resistores de 3 Ω (i2) y 6 Ω (i3) en paralelo.

Planteo por lazos: iA en el lazo 1 (fuente, 8 Ω y 3 Ω) e iB en el lazo 2 (3 Ω y 6 Ω), ambas horarias. Entonces
i1 = iA, i2 = iA − iB, i3 = iB.

Respuesta del libro: i1 = 3 A, i2 = 2 A, i3 = 1 A, v1 = 24 V, v2 = v3 = 6 V (el libro imprime "6 A" por errata de
unidad).
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema de lazos A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              iA      iB
    A = np.array([[8 + 3, -3.0],     # lazo 1: −30 + 8·iA + 3(iA − iB) = 0
                  [-3.0,   3 + 6]])  # lazo 2: 3(iB − iA) + 6·iB = 0
    # fmt: on
    b = np.array([30.0, 0.0])
    i_a, i_b = linalg.solve(A, b)
    i1, i2, i3 = i_a, i_a - i_b, i_b
    potencias = {
        'R 8 Ω': 8 * i1**2,
        'R 3 Ω': 3 * i2**2,
        'R 6 Ω': 6 * i3**2,
        'V 30 V': 30 * (-i1),  # i1 sale por su terminal +
    }
    return {
        'A': A,
        'b': b,
        'i1': i1,
        'i2': i2,
        'i3': i3,
        'v1': 8 * i1,
        'v2': 3 * i2,
        'v3': 6 * i3,
        'i_V': -i1,
        'potencias': potencias,
    }


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz de lazos A:\n', r['A'])
    print('Vector b:', r['b'])
    for k in ('i1', 'i2', 'i3'):
        print(f'{k} = {r[k]:.4f} A')
    for k in ('v1', 'v2', 'v3'):
        print(f'{k} = {r[k]:.4f} V')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
