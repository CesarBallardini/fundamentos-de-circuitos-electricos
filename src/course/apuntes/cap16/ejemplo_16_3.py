"""Ejemplo 16.3 (Alexander y Sadiku, 3.ª ed., sección 16.2, p. 721): un inductor con corriente inicial.

Un inductor L conducía Io; en t = 0 queda en un lazo con un resistor R y una fuente de cd Vo. Con el modelo en
serie del inductor (fuente L·Io):

    (R + sL)·I = Vo/s + L·Io   →   I(s) = (L·Io·s + Vo)/[s(Ls + R)] = Io/(s + R/L) + (Vo/L)/[s(s + R/L)]

    i(t) = (Io − Vo/R)e^(−t/τ) + Vo/R,   τ = L/R

El libro resuelve en forma literal; para calcular se usan datos supuestos: R = 2 Ω, L = 1 H, Io = 1 A, Vo = 10 V.

Respuesta del libro: i(t) = (Io − Vo/R)e^(−t/τ) + Vo/R (con τ = L/R; el libro escribe τ = R/L, una errata).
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
    R, L, Io, Vo = 2.0, 1.0, 1.0, 10.0  # datos supuestos
    num = [L * Io, Vo]  # I(s) = (L·Io·s + Vo)/[s(Ls + R)]
    den = np.polymul([1.0, 0.0], [L, R])
    tau = -1.0 / np.roots([L, R])[0]  # el polo es −R/L
    return {
        'tau [s]': float(tau),
        'i final [A]': residuo(num, den, 0.0).real,
        'i(0.5 s) [A]': inversa(num, den, 0.5),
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
