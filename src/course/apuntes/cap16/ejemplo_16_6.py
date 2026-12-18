"""Ejemplo 16.6 (Alexander y Sadiku, 3.ª ed., sección 16.3, p. 724): equivalente de Thevenin con fuente dependiente.

La fuente 10u(t) A alimenta dos ramas en paralelo: una fuente de tensión controlada 2ix en serie con 5 Ω, y un
inductor de 2 H en serie con la carga de 5 Ω, que lleva ix y cuya tensión es vo. Sin carga, ix = 0, la fuente
controlada vale cero y Vth = 5·10/s = 50/s; con los bornes en cortocircuito, Isc = 50/[s(2s + 3)], así que
Zth = Vth/Isc = 2s + 3. Con la carga:

    Vo = 5·Vth/(5 + Zth) = 250/[s(2s + 8)] = 125/[s(s + 4)]

Respuesta del libro: vo(t) = 31.25(1 − e^(−4t))u(t) V.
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
    vth = 5.0 * 10.0  # Vth = 50/s
    zth = [2.0, 3.0]  # Zth = Vth/Isc = 2s + 3
    carga = 5.0
    num = [carga * vth]  # Vo = 5·Vth/(5 + Zth)
    den = np.polymul([1.0, 0.0], np.polyadd([carga], zth))
    polo = np.roots(np.polyadd([carga], zth))[0]
    return {
        'polo [1/s]': float(polo),
        'vo final [V]': residuo(num, den, 0.0).real,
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
