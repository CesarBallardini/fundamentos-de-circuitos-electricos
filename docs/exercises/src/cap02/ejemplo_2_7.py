"""Ejemplo 2.7 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK en un nodo con una fuente dependiente.

Circuito de la figura 2.25: entre el nodo a y la referencia hay tres ramas en paralelo: una fuente de corriente
controlada por corriente que empuja 0.5·io hacia a, el resistor de 4 Ω (por el que baja io, con vo positiva arriba)
y una fuente de 3 A que también empuja hacia a.

Planteo nodal (MNA) con la corriente de control io como incógnita más: una fila de LCK en a y una fila con la ley de
Ohm del resistor, que define io.

Respuesta del libro: io = 6 A, vo = 24 V.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              vo     io
    A = np.array([[1/4,  -0.5],   # nodo a: vo/4 − 0.5·io = 3 (sale por R, entran las fuentes)
                  [1/4,  -1.0]])  # control: io = vo/4
    # fmt: on
    b = np.array([3.0, 0.0])
    vo, io = linalg.solve(A, b)
    potencias = {
        'R 4 Ω': vo**2 / 4,
        'I 3 A': vo * (-3.0),  # empuja 3 A hacia a: sale por el terminal de arriba
        'F 0.5io': vo * (-0.5 * io),
    }
    return {'A': A, 'b': b, 'vo': vo, 'io': io, 'potencias': potencias}


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz A:\n', r['A'])
    print('Vector b:', r['b'])
    print(f'io = {r["io"]:.4f} A')
    print(f'vo = {r["vo"]:.4f} V')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
