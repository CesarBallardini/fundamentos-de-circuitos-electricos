"""Problema 16.29 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): transformador ideal con carga RC.

La fuente 10e^(−t) V alimenta por 1 Ω (corriente io) el primario de un transformador ideal 1:2; el secundario
tiene 0.25 F en paralelo con 8 Ω, con el capacitor descargado. La carga reflejada al primario es la del
secundario dividida por n² = 4:

    Z2 = 8 ∥ 4/s = 8/(2s + 1),   Z2/n² = 2/(2s + 1)   →   Io = Vs/(1 + 2/(2s + 1)) = Vs·(2s + 1)/(2s + 3)

    Io(s) = 10(2s + 1)/[(s + 1)(2s + 3)]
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
    num = 10 * np.array([2.0, 1.0])  # Io(s) = 10(2s + 1)/[(s + 1)(2s + 3)]
    den = np.polymul([1.0, 1.0], [2.0, 3.0])
    return {
        'Io(s) [A·s]': r'$\frac{10s + 5}{(s + 1)(s + 1.5)}$',
        'io(t) [A]': '$-10e^{-t} + 20e^{-1.5t}$',
        'io(0.5 s) [A]': inversa(num, den, 0.5),
        'io(1 s) [A]': inversa(num, den, 1.0),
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
