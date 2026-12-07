"""Ejemplo 1.7 (Alexander y Sadiku, 3.ª ed., sección 1.6): potencia de cada elemento de un circuito.

Circuito de la figura 1.15: fuente de 20 V (elemento 1, nodo a), elemento 2 entre los nodos a y b (12 V con 5 A),
elemento 3 del nodo b a tierra (8 V con 6 A) y una fuente de corriente controlada por corriente (elemento 4) que
empuja 0.2·I de tierra al nodo b, con I la corriente del elemento 2.

El libro da los elementos 2 y 3 sólo por su tensión y su corriente. Para tener un circuito que se pueda resolver,
cada uno se modela con el resistor que fija ese punto de trabajo, R = v/i: R2 = 12/5 = 2.4 Ω y R3 = 8/6 = 4/3 Ω.

Planteo por análisis nodal modificado (MNA), el mismo que arma SPICE: incógnitas va, vb, la corriente de control I
(de a a b por R2) y la corriente iV de la fuente de 20 V (de + a −, por dentro).

Respuesta del libro: p1 = −100 W, p2 = 60 W, p3 = 48 W, p4 = −8 W.
"""

import sys

import numpy as np
from scipy import linalg

R2 = 12 / 5
R3 = 8 / 6


def resolver():
    """Arma el sistema MNA A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              va    vb      I        iV
    A = np.array([[0.0,  0.0,    1.0,     1.0],   # nodo a: I + iV = 0
                  [0.0,  1/R3,  -1 - 0.2, 0.0],   # nodo b: vb/R3 − I − 0.2·I = 0
                  [1.0, -1.0,   -R2,      0.0],   # elemento 2: va − vb = R2·I
                  [1.0,  0.0,    0.0,     0.0]])  # fuente: va = 20
    # fmt: on
    b = np.array([0.0, 0.0, 0.0, 20.0])
    va, vb, i_c, i_v = linalg.solve(A, b)
    # Potencia absorbida por cada elemento (convención pasiva); la suma debe ser cero.
    potencias = {
        'p1 (fuente de 20 V)': va * i_v,  # iV entra por su terminal +
        'p2 (elemento 2)': (va - vb) * i_c,
        'p3 (elemento 3)': vb**2 / R3,
        'p4 (fuente 0.2I)': vb * (-0.2 * i_c),  # la corriente sale por el terminal de arriba (b)
    }
    p1, p2, p3, p4 = potencias.values()
    return {
        'A': A,
        'b': b,
        'va': va,
        'vb': vb,
        'I': i_c,
        'i_V': i_v,
        'p1': p1,
        'p2': p2,
        'p3': p3,
        'p4': p4,
        'potencias': potencias,
    }


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz MNA A:\n', r['A'])
    print('Vector b:', r['b'])
    print(f'va = {r["va"]:.4f} V')
    print(f'vb = {r["vb"]:.4f} V')
    print(f'I  = {r["I"]:.4f} A (por el elemento 2, de a a b)')
    print(f'iV = {r["i_V"]:.4f} A (por la fuente de 20 V, de + a −)')
    for nombre, p in r['potencias'].items():
        print(f'  {nombre} = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
