"""Ejemplo 2.6 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK en un lazo con una fuente dependiente.

Circuito de la figura 2.23: un solo lazo con la fuente de 12 V (+ arriba, a la izquierda), el resistor de 4 Ω arriba,
la fuente de tensión controlada por tensión 2·vo (+ a la izquierda), la fuente de 4 V a la derecha (+ abajo) y el
resistor de 6 Ω abajo, con vo positiva en su extremo izquierdo.

Planteo por lazos: la corriente de lazo i (horaria) y, como en el análisis nodal modificado, la variable de control
vo como incógnita más, con su propia fila (la ley de Ohm del resistor de 6 Ω: vo = −6i).

Respuesta del libro: i = −8 A, vo = 48 V.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema A·x = b, lo resuelve y calcula la potencia absorbida por cada elemento."""
    # fmt: off
    #              i       vo
    A = np.array([[4 + 6,  2.0],   # lazo: −12 + 4i + 2vo − 4 + 6i = 0
                  [6.0,    1.0]])  # control: vo = −6i
    # fmt: on
    b = np.array([12.0 + 4.0, 0.0])
    i, vo = linalg.solve(A, b)
    potencias = {
        'R 4 Ω': 4 * i**2,
        'R 6 Ω': 6 * i**2,
        'V 12 V': 12 * (-i),  # i sale por su terminal +
        'E 2vo': 2 * vo * i,  # i entra por su terminal +
        'V 4 V': 4 * (-i),  # i entra por su terminal − (arriba)
    }
    return {'A': A, 'b': b, 'i': i, 'vo': vo, 'i_V12': -i, 'potencias': potencias}


def main():
    """Imprime la matriz, la solución y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz A:\n', r['A'])
    print('Vector b:', r['b'])
    print(f'i  = {r["i"]:.4f} A')
    print(f'vo = {r["vo"]:.4f} V')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
