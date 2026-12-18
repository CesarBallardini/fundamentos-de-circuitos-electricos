"""Problema de práctica 10.1 (Alexander y Sadiku, 3.ª ed., sección 10.2): análisis nodal en ca.

Circuito de la figura 10.3, con ω = 2 rad/s: fuente de corriente de 10 sen 2t A que entra al nodo 1, 2 Ω del nodo
1 a tierra (su tensión es vx = v1), capacitor de 0.2 F entre los nodos 1 y 2, bobina de 2 H del nodo 2 a tierra,
4 Ω entre el nodo 2 y el nodo 3, y fuente de tensión dependiente 3vx en el nodo 3.

Planteo MNA con fasores en referencia coseno: 10 sen 2t = 10 cos(2t − 90°), así que la fuente es 10∠−90° A.
Incógnitas V1, V2, V3 y la corriente IE de la fuente dependiente.

Respuesta del libro: v1(t) = 11.32 sen(2t + 60.01°) V, v2(t) = 33.02 sen(2t + 57.12°) V.
"""

import sys

import numpy as np
from scipy import linalg

W = 2.0  # rad/s


def fasor(z):
    """Texto 'módulo∠ángulo°' de un número complejo."""
    return f'{abs(z):.4f}∠{np.degrees(np.angle(z)):.2f}°'


def resolver():
    """Plantea el sistema MNA A·x = b, lo resuelve y calcula la potencia compleja absorbida por cada elemento."""
    i_s = 10 * np.exp(-1j * np.pi / 2)  # 10 sen 2t A
    y_2 = 1 / 2
    y_c = 1j * W * 0.2  # 0.2 F: Z = −j2.5 Ω
    y_l = 1 / (1j * W * 2.0)  # 2 H: Z = j4 Ω
    y_4 = 1 / 4
    # fmt: off
    #              V1          V2                 V3     IE
    A = np.array([[y_2 + y_c, -y_c,               0,     0],   # nodo 1: entra Is
                  [-y_c,       y_c + y_l + y_4,  -y_4,   0],   # nodo 2
                  [0,         -y_4,               y_4,   1],   # nodo 3
                  [-3,         0,                 1,     0]],  # fuente dependiente: V3 = 3·vx = 3·V1
                 dtype=complex)
    # fmt: on
    b = np.array([i_s, 0, 0, 0], dtype=complex)
    v1, v2, v3, i_e = linalg.solve(A, b)
    potencias = {
        'R 2 Ω': 0.5 * v1 * np.conj(y_2 * v1),
        'C 0.2 F': 0.5 * (v1 - v2) * np.conj(y_c * (v1 - v2)),
        'L 2 H': 0.5 * v2 * np.conj(y_l * v2),
        'R 4 Ω': 0.5 * (v2 - v3) * np.conj(y_4 * (v2 - v3)),
        'I 10 sen 2t': 0.5 * (0 - v1) * np.conj(i_s),  # la corriente va de tierra al nodo 1
        'E 3vx': 0.5 * v3 * np.conj(i_e),
    }
    return {'A': A, 'b': b, 'V1': v1, 'V2': v2, 'V3': v3, 'potencias': potencias}


def main():
    """Imprime los fasores, las respuestas en el tiempo (en seno, como el libro) y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    for k in ('V1', 'V2'):
        z = r[k]
        print(f'{k} = {fasor(z)} V (referencia coseno)')
        print(f'{k.lower()}(t) = {abs(z):.3f} sen(2t + {np.degrees(np.angle(z)) + 90:.2f}°) V')
    for nombre, s in r['potencias'].items():
        print(f'  S({nombre}) = {s.real:9.4f} {s.imag:+9.4f}j VA')
    print(f'Suma de potencias complejas absorbidas: {abs(sum(r["potencias"].values())):.2e} VA')


if __name__ == '__main__':
    main()
