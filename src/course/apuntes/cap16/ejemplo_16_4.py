"""Ejemplo 16.4 (Alexander y Sadiku, 3.ª ed., sección 16.3, p. 722): un circuito con dos condiciones iniciales.

La fuente 10u(t) V alimenta por 10/3 Ω un inductor de 5 H y un capacitor de 0.1 F en paralelo; el inductor lleva
i(0) = −1 A hacia abajo y el capacitor tiene v(0) = 5 V. Con los modelos en paralelo, el nodo V1 multiplicado por s:

    (C·s² + s/R + 1/L)·V1 = Vs/R − i(0) + C·v(0)·s   →   V1(s) = (5s + 40)/[(s + 1)(s + 2)]

Los residuos de los polos −1 y −2 dan v1(t).

Respuesta del libro: V1 = 35/(s + 1) − 30/(s + 2) y v1(t) = (35e^(−t) − 30e^(−2t))u(t) V.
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
    R, L, C, Vs, i0, v0 = 10.0 / 3.0, 5.0, 0.1, 10.0, -1.0, 5.0
    num = [C * v0, Vs / R - i0]  # (C·s² + s/R + 1/L)·V1 = C·v0·s + Vs/R − i0
    den = [C, 1.0 / R, 1.0 / L]
    p1, p2 = sorted(np.roots(den).real, reverse=True)  # −1 y −2
    return {
        'K1 (polo −1) [V]': residuo(num, den, p1).real,
        'K2 (polo −2) [V]': residuo(num, den, p2).real,
        'v1(1 s) [V]': inversa(num, den, 1.0),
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
