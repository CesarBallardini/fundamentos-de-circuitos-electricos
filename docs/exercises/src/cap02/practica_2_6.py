"""Problema de práctica 2.6 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK con una fuente dependiente.

Circuito de la figura 2.24: un solo lazo con la fuente de 35 V (+ arriba, a la izquierda), el resistor de 10 Ω arriba
(vx positiva a la izquierda), la fuente de tensión controlada 2·vx a la derecha (+ arriba) y el resistor de 5 Ω abajo
(vo positiva a la izquierda).

Planteo por lazos: corriente de lazo i (horaria) y la variable de control vx como incógnita más, con la ley de Ohm
del resistor de 10 Ω como fila. Después, vo = −5i.

Respuesta del libro: vx = 10 V, vo = −5 V.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              i        vx
    A = np.array([[10 + 5,  2.0],   # lazo: −35 + 10i + 2vx + 5i = 0
                  [-10.0,   1.0]])  # control: vx = 10i
    # fmt: on
    b = np.array([35.0, 0.0])
    i, vx = linalg.solve(A, b)
    vo = -5 * i
    potencias = {
        'R 10 Ω': 10 * i**2,
        'R 5 Ω': 5 * i**2,
        'V 35 V': 35 * (-i),  # i sale por su terminal +
        'E 2vx': 2 * vx * i,  # i entra por su terminal + (arriba)
    }
    return {'A': A, 'b': b, 'i': i, 'vx': vx, 'vo': vo, 'i_V35': -i, 'potencias': potencias}


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz A:\n', r['A'])
    print('Vector b:', r['b'])
    print(f'i  = {r["i"]:.4f} A')
    print(f'vx = {r["vx"]:.4f} V')
    print(f'vo = {r["vo"]:.4f} V')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
