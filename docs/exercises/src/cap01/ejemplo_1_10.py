"""Ejemplo 1.10 (Alexander y Sadiku, 3.ª ed., sección 1.8): corriente por el resistor de 8 Ω.

Circuito de la figura 1.20: fuente de 5 V (+ arriba, nodo a), resistor de 2 Ω de a al nodo 1, resistor de 8 Ω del
nodo 1 a tierra, resistor de 4 Ω del nodo 1 al nodo b y fuente de 3 V con su + abajo (tierra) y su − en b.

Planteo por análisis de lazo (el libro lo menciona como alternativa al nodal): iA en el lazo izquierdo e iB en el
derecho, ambas en sentido horario. La corriente que baja por el resistor de 8 Ω es iA − iB.

Respuesta del libro: i8 = 0.25 A, v1 = 2 V; i1 = −1.5 A (del nodo 1 hacia la fuente de 5 V) e i3 = 1.25 A.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema de lazos A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              iA      iB
    A = np.array([[2 + 8, -8.0],     # lazo A: −5 + 2·iA + 8(iA − iB) = 0
                  [-8.0,   8 + 4]])  # lazo B: 8(iB − iA) + 4·iB − 3 = 0
    # fmt: on
    b = np.array([5.0, 3.0])
    i_a, i_b = linalg.solve(A, b)
    i8 = i_a - i_b
    v1 = 8 * i8
    potencias = {
        'R 2 Ω': 2 * i_a**2,
        'R 8 Ω': 8 * i8**2,
        'R 4 Ω': 4 * i_b**2,
        'V 5 V': 5 * (-i_a),  # iA sale por el terminal +
        'V 3 V': 3 * (-i_b),  # iB entra por el terminal − (arriba) y sale por el + (abajo)
    }
    return {
        'A': A,
        'b': b,
        'iA': i_a,
        'iB': i_b,
        'i8': i8,
        'v1': v1,
        'i1': -i_a,
        'i3': i_b,
        'i_V5': -i_a,  # corriente de + a − por dentro de cada fuente, como la reporta SPICE
        'i_V3': -i_b,
        'potencias': potencias,
    }


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz de lazos A:\n', r['A'])
    print('Vector b:', r['b'])
    print(f'iA = {r["iA"]:.4f} A, iB = {r["iB"]:.4f} A')
    print(f'i8 = {r["i8"]:.4f} A (hacia abajo por el resistor de 8 Ω)')
    print(f'v1 = {r["v1"]:.4f} V')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
