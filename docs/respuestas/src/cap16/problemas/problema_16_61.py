"""Problema 16.61 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): admitancia con un polo y un cero.

Y(s) = K(s + 1)/(s + 3), con K = Y(∞) = 0.25 S. Al conectar una batería de 8 V, I = Y·8/s = 2(s + 1)/[s(s + 3)].
Una red que la realiza: 4 Ω en serie con 8 Ω ∥ 1/8 F, porque 1/Y = 4 + 8/(s + 1).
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
    K, E = 0.25, 8.0
    num = K * E * np.array([1.0, 1.0])  # I(s) = K·E·(s + 1)/[s(s + 3)]
    den = np.polymul([1.0, 0.0], [1.0, 3.0])
    return {
        'a) Y(s) [S]': r'$\frac{0.25s + 0.25}{s + 3}$',
        'b) i(t) [A]': '$0.6667 + 1.333e^{-3t}$',
        'b) i(0.5 s) [A]': inversa(num, den, 0.5),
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
