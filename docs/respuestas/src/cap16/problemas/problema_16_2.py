"""Problema 16.2 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): tensión en el resistor de 2 Ω de una red RLC.

La fuente vs = 4u(t) V llega al nodo x a través de un inductor de 1 H; de x bajan un resistor de 2 Ω y una rama
serie de 1/8 F y 4 Ω. Sin energía inicial. Nodo x en s, con Vs = 4/s:

    (4/s − Vx)/s = Vx/2 + Vx/(4 + 8/s)   →   Vx(s) = 16(s + 2)/[s(3s² + 8s + 8)]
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
    num = 16 * np.array([1.0, 2.0])  # Vx(s) = 16(s + 2)/[s(3s² + 8s + 8)]
    den = np.polymul([3.0, 8.0, 8.0], [1.0, 0.0])
    return {
        'Vx(s) [V·s]': r'$\frac{5.333s + 10.67}{s(s^{2} + 2.667s + 2.667)}$',
        'vx(t) [V]': r'$4 - 4e^{-1.333t}\cos(0.9428t)$',
        'vx(0.5 s) [V]': inversa(num, den, 0.5),
        'vx(2 s) [V]': inversa(num, den, 2.0),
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
