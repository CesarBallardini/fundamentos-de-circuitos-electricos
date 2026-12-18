"""Problema 16.41 (Alexander y Sadiku, 3.ª ed., sección 16.4): RL paralelo con corriente inicial.

La fuente is = 2e^(−t) A alimenta 4 Ω en paralelo con 1 H, que lleva iL(0) = −2 A. Con el modelo en serie del
inductor, V = s·IL − L·iL(0) = s·IL + 2, y la LCK da

    Is = V/4 + IL   →   IL(s) = (4Is − 2)/(s + 4) = (6 − 2s)/[(s + 1)(s + 4)]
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
    num = [-2.0, 6.0]  # IL(s) = (6 − 2s)/[(s + 1)(s + 4)]
    den = np.polymul([1.0, 1.0], [1.0, 4.0])
    return {
        'IL(s) [A·s]': r'$\frac{-2s + 6}{(s + 1)(s + 4)}$',
        'iL(t) [A]': '$2.667e^{-t} - 4.667e^{-4t}$',
        'iL(0.5 s) [A]': inversa(num, den, 0.5),
        'iL(1 s) [A]': inversa(num, den, 1.0),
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
