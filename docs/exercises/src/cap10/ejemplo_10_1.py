"""Ejemplo 10.1 (Alexander y Sadiku, 3.ª ed., sección 10.2): análisis nodal en ca con una fuente dependiente.

Circuito de la figura 10.1, con ω = 4 rad/s: fuente de 20 cos 4t V (nodo s), 10 Ω entre s y el nodo 1, capacitor
de 0.1 F del nodo 1 a tierra (su corriente es ix), bobina de 1 H entre los nodos 1 y 2, fuente de corriente
dependiente 2ix que entra al nodo 2 y bobina de 0.5 H del nodo 2 a tierra.

Planteo MNA con fasores (referencia coseno): incógnitas Vs, V1, V2 y la corriente IV de la fuente (de + a −, por
dentro). La fuente dependiente aporta −2·jωC·V1 a la fila del nodo 2: la matriz deja de ser simétrica.

Respuesta del libro: ix = 7.59 cos(4t + 108.4°) A.
"""

import sys

import numpy as np
from scipy import linalg

W = 4.0  # rad/s


def fasor(z):
    """Texto 'módulo∠ángulo°' de un número complejo."""
    return f'{abs(z):.4f}∠{np.degrees(np.angle(z)):.2f}°'


def resolver():
    """Arma el sistema MNA A·x = b, lo resuelve y calcula la potencia compleja absorbida por cada elemento."""
    y_r = 1 / 10
    y_c = 1j * W * 0.1  # capacitor de 0.1 F: Z = −j2.5 Ω
    y_l1 = 1 / (1j * W * 1.0)  # bobina de 1 H: Z = j4 Ω
    y_l2 = 1 / (1j * W * 0.5)  # bobina de 0.5 H: Z = j2 Ω
    # fmt: off
    #              Vs     V1                    V2            IV
    A = np.array([[y_r,  -y_r,                  0,            1],   # nodo s
                  [-y_r,  y_r + y_c + y_l1,    -y_l1,         0],   # nodo 1
                  [0,    -y_l1 - 2 * y_c,       y_l1 + y_l2,  0],   # nodo 2: entra 2 Ix = 2·jωC·V1
                  [1,     0,                    0,            0]],  # fuente: Vs = 20∠0°
                 dtype=complex)
    # fmt: on
    b = np.array([0, 0, 0, 20], dtype=complex)
    vs, v1, v2, i_v = linalg.solve(A, b)
    ix = y_c * v1
    # Potencia compleja absorbida, S = ½·V·I* (fasores de amplitud), con la convención pasiva.
    potencias = {
        'R 10 Ω': 0.5 * (vs - v1) * np.conj(y_r * (vs - v1)),
        'C 0.1 F': 0.5 * v1 * np.conj(ix),
        'L 1 H': 0.5 * (v1 - v2) * np.conj(y_l1 * (v1 - v2)),
        'L 0.5 H': 0.5 * v2 * np.conj(y_l2 * v2),
        'V 20∠0°': 0.5 * vs * np.conj(i_v),
        'F 2ix': 0.5 * (0 - v2) * np.conj(2 * ix),  # la corriente 2ix va de tierra al nodo 2
    }
    return {'A': A, 'b': b, 'V1': v1, 'V2': v2, 'Ix': ix, 'potencias': potencias}


def main():
    """Imprime los fasores, la respuesta en el tiempo y el balance de potencias."""
    sys.stdout.reconfigure(encoding='utf-8')  # ∠ y Ω, también al redirigir la salida en Windows
    r = resolver()
    print(f'V1 = {fasor(r["V1"])} V')
    print(f'V2 = {fasor(r["V2"])} V')
    print(f'Ix = {fasor(r["Ix"])} A')
    print(f'ix(t) = {abs(r["Ix"]):.3f} cos(4t + {np.degrees(np.angle(r["Ix"])):.2f}°) A')
    for nombre, s in r['potencias'].items():
        print(f'  S({nombre}) = {s.real:9.4f} {s.imag:+9.4f}j VA')
    print(f'Suma de potencias complejas absorbidas: {abs(sum(r["potencias"].values())):.2e} VA')


if __name__ == '__main__':
    main()
