"""Problema 16.10 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): capacitor con un equivalente de Thevenin.

La fuente 10e^(−2t) V llega por 1 Ω al nodo o, con 0.25 F a tierra y una rama de 1 H y 2 Ω en serie. Sin energía
inicial. Visto por la rama de 1 H y 2 Ω, el resto es un equivalente de Thevenin:

    Vth = Vs·(4/s)/(1 + 4/s) = 4Vs/(s + 4) = 40/[(s + 2)(s + 4)],   Zth = (4/s)/(1 + 4/s) = 4/(s + 4)

    Vo = Vth·(s + 2)/(s + 2 + Zth) = 40/[(s + 2)(s + 4) + 4] = 40/(s² + 6s + 12)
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
    num = [40.0]  # Vo(s) = 40/[(s + 2)(s + 4) + 4]
    den = np.polyadd(np.polymul([1.0, 2.0], [1.0, 4.0]), [4.0])
    return {
        'Vth(s) [V·s]': r'$\frac{40}{(s + 2)(s + 4)}$',
        'Zth(s) [Ω]': r'$\frac{4}{s + 4}$',
        'Vo(s) [V·s]': r'$\frac{40}{s^{2} + 6s + 12}$',
        'vo(t) [V]': r'$23.09e^{-3t}\sin(1.732t)$',
        'vo(0.5 s) [V]': inversa(num, den, 0.5),
        'vo(1 s) [V]': inversa(num, den, 1.0),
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
