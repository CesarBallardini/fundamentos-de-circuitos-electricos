"""Problema 16.54 (Alexander y Sadiku, 3.ª ed., sección 16.6): dos sistemas de primer orden en cascada.

H1 = 3/(s + 1) y H2 = 1/(s + 4) en cascada: H = H1·H2 = 3/[(s + 1)(s + 4)] (la convolución h1 ∗ h2 en el
tiempo). a) h(t) = e^(−t) − e^(−4t). b) Los polos, −1 y −4, están en el semiplano izquierdo: es estable.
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
    num = [3.0]  # H(s) = H1·H2 = 3/[(s + 1)(s + 4)]
    den = np.polymul([1.0, 1.0], [1.0, 4.0])
    return {
        'H(s)': r'$\frac{3}{(s + 1)(s + 4)}$',
        'a) h(t) [1/s]': '$e^{-t} - e^{-4t}$',
        'a) h(0.5 s) [1/s]': inversa(num, den, 0.5),
        'a) h(1 s) [1/s]': inversa(num, den, 1.0),
        'b) estable': 'sí: polos en −1 y −4, en el semiplano izquierdo',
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
