"""Ejemplo 16.2 (Alexander y Sadiku, 3.ª ed., sección 16.2, p. 720): capacitor cargado, fuente exponencial e impulso.

La fuente 10e^(−t)u(t) V llega por 10 Ω al nodo superior; de él bajan 10 Ω, un capacitor de 0.1 F con vo(0) = 5 V
y una fuente 2δ(t) A que entra en el nodo. En s: la fuente es 10/(s + 1), el impulso es 2 y el capacitor lleva en
paralelo su fuente C·vo(0) = 0.5 A. El nodo, multiplicado por 10:

    10/(s + 1) + 25 = (s + 2)·Vo   →   Vo(s) = (25s + 35)/[(s + 1)(s + 2)] = A/(s + 1) + B/(s + 2)

El teorema del valor inicial da vo(0⁺) = 25 V: el impulso de 2 A·s agrega 20 V a los 5 V iniciales.

Respuesta del libro: A = 10, B = 15 y vo(t) = (10e^(−t) + 15e^(−2t))u(t) V.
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


def residuo(num, den, p):
    """Residuo de N(s)/D(s) en un polo simple p: N(p)/D′(p)."""
    return complex(np.polyval(num, p) / np.polyval(np.polyder(den), p))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    num = np.polyadd([10.0], 25.0 * np.array([1.0, 1.0]))  # 10 + 25(s + 1) = 25s + 35
    den = np.polymul([1.0, 1.0], [1.0, 2.0])
    return {
        'A [V]': residuo(num, den, -1.0).real,
        'B [V]': residuo(num, den, -2.0).real,
        'vo(0+) [V]': num[0] / den[0],
        'vo(0.5 s) [V]': inversa(num, den, 0.5),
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
