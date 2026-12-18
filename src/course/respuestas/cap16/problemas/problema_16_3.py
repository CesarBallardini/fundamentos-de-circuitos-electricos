"""Problema 16.3 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): inductor con un escalón y un impulso.

La fuente is = 4u(t) + 2δ(t) mA está en paralelo con un resistor de 2 Ω y con una rama de 1 Ω en serie con
0.2 H, que lleva i. Divisor de corriente en s, con Is = 4/s + 2 = (2s + 4)/s (en mA):

    I = Is·2/(2 + 1 + 0.2s) = 10·Is/(s + 15)   →   I(s) = (20s + 40)/[s(s + 15)]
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
    num = 10 * np.array([2.0, 4.0])  # I(s) = 10(2s + 4)/[s(s + 15)], en mA
    den = np.polymul([1.0, 0.0], [1.0, 15.0])
    return {
        'I(s) [mA·s]': r'$\frac{20s + 40}{s(s + 15)}$',
        'i(t) [mA]': '$2.667 + 17.33e^{-15t}$',
        'i(0.05 s) [mA]': inversa(num, den, 0.05),
        'i(0.2 s) [mA]': inversa(num, den, 0.2),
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
