"""Ejemplo 2.12 (Alexander y Sadiku, 3.ª ed., sección 2.6): resistores en serie y en paralelo, divisores.

Circuito de la figura 2.42a: fuente de 12 V (+ arriba), resistor de 4 Ω (corriente i) hasta el nodo a y, de a a la
referencia b, los resistores de 6 Ω y 3 Ω en paralelo; io es la corriente por el de 3 Ω y vo la tensión de a.

Planteo MNA del circuito original: incógnitas vs, va y la corriente iV por la fuente (de + a −, por dentro).
La reducción del libro (6 ∥ 3 = 2 Ω, divisor de tensión y divisor de corriente) se calcula aparte, en
'reduccion', y las pruebas exigen que coincida con el MNA.

Respuesta del libro: vo = 4 V, io = 4/3 A, potencia en el resistor de 3 Ω: 5.333 W.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema MNA A·x = b, lo resuelve y lo compara con la reducción serie-paralelo."""
    # fmt: off
    #              vs     va                 iV
    A = np.array([[1/4,  -1/4,               1.0],   # nodo s
                  [-1/4,  1/4 + 1/6 + 1/3,   0.0],   # nodo a
                  [1.0,   0.0,               0.0]])  # fuente: vs = 12
    # fmt: on
    b = np.array([0.0, 0.0, 12.0])
    vs, va, i_v = linalg.solve(A, b)
    vo = va
    io = vo / 3
    potencias = {
        'R 4 Ω': (vs - va) ** 2 / 4,
        'R 6 Ω': va**2 / 6,
        'R 3 Ω': va**2 / 3,
        'V 12 V': vs * i_v,
    }
    # Reducción del libro: 6 ∥ 3, divisor de tensión entre 4 Ω y 2 Ω, divisor de corriente entre 6 Ω y 3 Ω.
    r_par = 6 * 3 / (6 + 3)
    i_red = 12 / (4 + r_par)
    reduccion = {'vo': r_par / (r_par + 4) * 12, 'io': 6 / (6 + 3) * i_red, 'i': i_red}
    return {
        'A': A,
        'b': b,
        'vo': vo,
        'io': io,
        'i': -i_v,
        'i_V': i_v,
        'p3': potencias['R 3 Ω'],
        'potencias': potencias,
        'reduccion': reduccion,
    }


def main():
    """Imprime la matriz, la solución, la reducción y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    np.set_printoptions(precision=4, suppress=True)
    print('Matriz MNA A:\n', r['A'])
    print('Vector b:', r['b'])
    print(f'vo = {r["vo"]:.4f} V (divisor de tensión: {r["reduccion"]["vo"]:.4f} V)')
    print(f'io = {r["io"]:.4f} A (divisor de corriente: {r["reduccion"]["io"]:.4f} A)')
    print(f'P(3 Ω) = {r["p3"]:.4f} W')
    for nombre, p in r['potencias'].items():
        print(f'  P({nombre}) = {p:9.4f} W')
    print(f'Suma de potencias absorbidas: {sum(r["potencias"].values()):.2e} W')


if __name__ == '__main__':
    main()
