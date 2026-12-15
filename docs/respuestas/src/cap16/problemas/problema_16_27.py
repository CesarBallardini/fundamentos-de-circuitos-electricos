"""Problema 16.27 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): escalera con dos bobinas acopladas.

La fuente 10e^(−3t) V alimenta L1 = 2 H (punto del lado de la fuente) hasta el nodo n, con 1 Ω a tierra; de n,
L2 = 2 H (punto en n) llega al nodo q, con 1 Ω a tierra; M = 1 H. Sin energía inicial. Mallas en s, con i1 e i2
las corrientes de las bobinas, que entran por los puntos:

    (2s + 1)·I1 + (s − 1)·I2 = Vs          (s − 1)·I1 + (2s + 2)·I2 = 0

El determinante es 3s² + 8s + 1; I1 = Vs(2s + 2)/Δ e I2 = −Vs(s − 1)/Δ, con Vs = 10/(s + 3).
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
    den = np.polymul([1.0, 3.0], [3.0, 8.0, 1.0])  # (s + 3)·Δ, Δ = (2s + 1)(2s + 2) − (s − 1)²
    num1 = 10 * np.array([2.0, 2.0])  # I1(s)
    num2 = -10 * np.array([1.0, -1.0])  # I2(s)
    return {
        'I1(s) [A·s]': r'$\frac{6.667s + 6.667}{(s + 0.1315)(s + 2.535)(s + 3)}$',
        'I2(s) [A·s]': r'$\frac{-3.333s + 3.333}{(s + 0.1315)(s + 2.535)(s + 3)}$',
        'i1(t) [A]': '$0.8397e^{-0.1315t} + 9.16e^{-2.535t} - 10e^{-3t}$',
        'i1(0.5 s) [A]': inversa(num1, den, 0.5),
        'i2(t) [A]': '$0.547e^{-0.1315t} - 10.55e^{-2.535t} + 10e^{-3t}$',
        'i2(0.5 s) [A]': inversa(num2, den, 0.5),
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
