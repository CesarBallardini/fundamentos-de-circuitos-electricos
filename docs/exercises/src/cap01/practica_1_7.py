"""Problema de práctica 1.7 (Alexander y Sadiku, 3.ª ed., sección 1.6): potencia de cada componente.

Circuito de la figura 1.16: elemento 1 a la izquierda (5 V, entrega 8 A por su terminal +, nodo l), fuente de 2 V
entre los nodos l (+) y m (−), fuente de tensión controlada por corriente 0.6·I del nodo m (+) a tierra, por la que
bajan 3 A, y elemento 4 del nodo m a tierra (3 V, por el que baja I = 5 A).

Los elementos 1 y 4 se dan sólo por su tensión y su corriente. Se modelan con fuentes de corriente: 8 A hacia
arriba en el elemento 1 y 5 A hacia abajo en el elemento 4. Un resistor no sirve para el elemento 4: valdría
3/5 = 0.6 Ω, la misma ley que la fuente controlada (v = 0.6·I), y el sistema quedaría singular.

Planteo MNA: incógnitas vl, vm, la corriente de control I, iV (por la fuente de 2 V) e iH (por la fuente
controlada), ambas de + a −, por dentro.

Respuesta del libro: p1 = −40 W, p2 = 16 W, p3 = 9 W, p4 = 15 W.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema MNA A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              vl    vm     I     iV    iH
    A = np.array([[0.0,  0.0,   0.0,  1.0,  0.0],   # nodo l: iV = 8 (lo que entrega el elemento 1)
                  [0.0,  0.0,   1.0, -1.0,  1.0],   # nodo m: −iV + iH + I = 0
                  [1.0, -1.0,   0.0,  0.0,  0.0],   # fuente de 2 V: vl − vm = 2
                  [0.0,  1.0,  -0.6,  0.0,  0.0],   # fuente controlada: vm − 0.6·I = 0
                  [0.0,  0.0,   1.0,  0.0,  0.0]])  # elemento 4: I = 5
    # fmt: on
    b = np.array([8.0, 0.0, 2.0, 0.0, 5.0])
    vl, vm, i_c, i_v, i_h = linalg.solve(A, b)
    potencias = {
        'p1 (elemento 1)': vl * (-8.0),  # los 8 A salen por su terminal +
        'p2 (fuente de 2 V)': (vl - vm) * i_v,
        'p3 (fuente 0.6I)': vm * i_h,
        'p4 (elemento 4)': vm * i_c,
    }
    p1, p2, p3, p4 = potencias.values()
    return {
        'A': A,
        'b': b,
        'vl': vl,
        'vm': vm,
        'I': i_c,
        'i_V': i_v,
        'i_H': i_h,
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
    print(f'vl = {r["vl"]:.4f} V')
    print(f'vm = {r["vm"]:.4f} V')
    print(f'I  = {r["I"]:.4f} A')
    print(f'iH = {r["i_H"]:.4f} A (por la fuente controlada, de + a −)')
    for nombre, p in r['potencias'].items():
        print(f'  {nombre} = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
