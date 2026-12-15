"""Problema 16.22 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): tensiones de nodo de una red RLC.

La fuente is = 12e^(−t) A entra en el nodo 1, con 1 Ω a tierra; un inductor de 4 H va al nodo 2, del que bajan
2 Ω y 1/3 F. Sin energía inicial. Con Z2 = 6/(2s + 3), la impedancia de entrada es 1 ∥ (4s + Z2):

    V1 = Is·(8s² + 12s + 6)/(8s² + 14s + 9)          V2 = V1·Z2/(4s + Z2) = 6·V1/(8s² + 12s + 6)

y con Is = 12/(s + 1): V1(s) = 12(8s² + 12s + 6)/[(s + 1)(8s² + 14s + 9)], V2(s) = 72/[(s + 1)(8s² + 14s + 9)].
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
    den = np.polymul([1.0, 1.0], [8.0, 14.0, 9.0])
    num1 = 12 * np.array([8.0, 12.0, 6.0])  # V1(s)
    num2 = [72.0]  # V2(s)
    return {
        'V1(s) [V·s]': r'$\frac{12s^{2} + 18s + 9}{(s + 1)(s^{2} + 1.75s + 1.125)}$',
        'V2(s) [V·s]': r'$\frac{9}{(s + 1)(s^{2} + 1.75s + 1.125)}$',
        'v1(t) [V]': r'$8e^{-t} + e^{-0.875t}(4\cos(0.5995t) - 5.838\sin(0.5995t))$',
        'v1(1 s) [V]': inversa(num1, den, 1.0),
        'v2(t) [V]': r'$24e^{-t} - e^{-0.875t}(24\cos(0.5995t) - 5.004\sin(0.5995t))$',
        'v2(1 s) [V]': inversa(num2, den, 1.0),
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
