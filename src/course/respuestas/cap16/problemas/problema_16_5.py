"""Problema 16.5 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): corriente del capacitor de un RLC paralelo.

La fuente is = e^(−2t) A está en paralelo con 1 H, 2 Ω y 0.5 F; io es la corriente del capacitor. Sin energía
inicial. Divisor de corriente en s, con Is = 1/(s + 2):

    Io = Is·(s/2)/(1/s + 1/2 + s/2) = Is·s²/(s² + s + 2)   →   Io(s) = s²/[(s + 2)(s² + s + 2)]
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
    num = [1.0, 0.0, 0.0]  # Io(s) = s²/[(s + 2)(s² + s + 2)]
    den = np.polymul([1.0, 2.0], [1.0, 1.0, 2.0])
    return {
        'Io(s) [A·s]': r'$\frac{s^{2}}{(s + 2)(s^{2} + s + 2)}$',
        'io(t) [A]': r'$e^{-2t} - 0.7559e^{-0.5t}\sin(1.323t)$',
        'io(0.5 s) [A]': inversa(num, den, 0.5),
        'io(2 s) [A]': inversa(num, den, 2.0),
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
