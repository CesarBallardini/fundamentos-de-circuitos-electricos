"""Ejemplo 10.2 (Alexander y Sadiku, 3.ª ed., sección 10.2): supernodo en ca.

Circuito de la figura 10.4 (dado con impedancias): fuente de 3∠0° A que entra al nodo 1, −j3 Ω del nodo 1 a tierra,
4 Ω entre los nodos 1 y 2, fuente de 10∠45° V entre los nodos 1 (+) y 2 (−), j6 Ω y 12 Ω del nodo 2 a tierra.
El resistor de 4 Ω queda en paralelo con la fuente: no cambia V1 ni V2.

Planteo MNA: incógnitas V1, V2 y la corriente IV de la fuente de tensión (de + a −, por dentro).

Respuesta del libro: V1 = 25.78∠−70.48° V, V2 = 31.41∠−87.18° V.
"""

import sys

import numpy as np
from scipy import linalg


def fasor(z):
    """Texto 'módulo∠ángulo°' de un número complejo."""
    return f'{abs(z):.4f}∠{np.degrees(np.angle(z)):.2f}°'


def resolver():
    """Arma el sistema MNA A·x = b, lo resuelve y calcula la potencia compleja absorbida por cada elemento."""
    y_c = 1 / (-3j)
    y_4 = 1 / 4
    y_l = 1 / 6j
    y_12 = 1 / 12
    e = 10 * np.exp(1j * np.radians(45))
    # fmt: off
    #              V1          V2                  IV
    A = np.array([[y_c + y_4, -y_4,                1],   # nodo 1: entran 3 A
                  [-y_4,       y_4 + y_l + y_12,  -1],   # nodo 2
                  [1,         -1,                  0]],  # fuente: V1 − V2 = 10∠45°
                 dtype=complex)
    # fmt: on
    b = np.array([3, 0, e], dtype=complex)
    v1, v2, i_v = linalg.solve(A, b)
    potencias = {
        '−j3 Ω': 0.5 * v1 * np.conj(y_c * v1),
        '4 Ω': 0.5 * (v1 - v2) * np.conj(y_4 * (v1 - v2)),
        'j6 Ω': 0.5 * v2 * np.conj(y_l * v2),
        '12 Ω': 0.5 * v2 * np.conj(y_12 * v2),
        'I 3∠0°': 0.5 * (0 - v1) * np.conj(3),
        'V 10∠45°': 0.5 * (v1 - v2) * np.conj(i_v),
    }
    return {'A': A, 'b': b, 'V1': v1, 'V2': v2, 'potencias': potencias}


def main():
    """Imprime los fasores y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    print(f'V1 = {fasor(r["V1"])} V')
    print(f'V2 = {fasor(r["V2"])} V')
    for nombre, s in r['potencias'].items():
        print(f'  S({nombre}) = {s.real:9.4f} {s.imag:+9.4f}j VA')
    print(f'Suma de potencias complejas absorbidas: {abs(sum(r["potencias"].values())):.2e} VA')


if __name__ == '__main__':
    main()
