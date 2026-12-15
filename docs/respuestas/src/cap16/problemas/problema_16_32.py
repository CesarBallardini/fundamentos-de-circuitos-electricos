"""Problema 16.32 (Alexander y Sadiku, 3.ª ed., sección 16.4): sistema de segundo orden ante dos entradas.

H(s) = (s + 3)/(s² + 4s + 5). a) Con un escalón unitario, X = 1/s e Y = (s + 3)/[s(s² + 4s + 5)].
b) Con la entrada 6te^(−2t), X = 6/(s + 2)² e Y = 6(s + 3)/[(s + 2)²(s² + 4s + 5)]: el par −2 ± j1 de la red y
el polo doble −2 de la entrada.
"""

import cmath
import math
import sys

import numpy as np
from scipy.signal import residue


def inversa(num, den, t):
    """Valor en t > 0 de la inversa de N(s)/D(s), por fracciones parciales (sin los impulsos de la parte entera).

    residue da los residuos r y los polos p; un polo repetido aparece seguido, con r/(s − p)^m para m = 1, 2, …,
    que en el tiempo es r·t^(m − 1)/(m − 1)!·e^(pt). Los pares complejos dan dos términos conjugados.
    """
    r, p, _ = residue(num, den)
    total = 0j
    m = 1
    for k in range(len(p)):
        m = m + 1 if k > 0 and abs(p[k] - p[k - 1]) < 1e-6 * max(1.0, abs(p[k])) else 1
        total += r[k] * t ** (m - 1) / math.factorial(m - 1) * cmath.exp(p[k] * t)
    return float(total.real)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    h_num, h_den = [1.0, 3.0], [1.0, 4.0, 5.0]  # H(s) = (s + 3)/(s² + 4s + 5)
    num_a, den_a = h_num, np.polymul(h_den, [1.0, 0.0])  # a) X = 1/s
    num_b, den_b = np.polymul(h_num, [6.0]), np.polymul(h_den, [1.0, 4.0, 4.0])  # b) X = 6/(s + 2)²
    return {
        'a) Y(s)': r'$\frac{s + 3}{s(s^{2} + 4s + 5)}$',
        'a) y(t)': r'$0.6 - e^{-2t}(0.6\cos(t) + 0.2\sin(t))$',
        'a) y(1 s)': inversa(num_a, den_a, 1.0),
        'b) Y(s)': r'$\frac{6s + 18}{(s + 2)^{2}(s^{2} + 4s + 5)}$',
        'b) y(t)': r'$6e^{-2t} + 6te^{-2t} - e^{-2t}(6\cos(t) + 6\sin(t))$',
        'b) y(1 s)': inversa(num_b, den_b, 1.0),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
