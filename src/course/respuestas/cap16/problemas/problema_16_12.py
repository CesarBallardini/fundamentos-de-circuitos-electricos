"""Problema 16.12 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): nodo RC con fuente de corriente e inductor.

La fuente 10e^(−t) V llega al nodo o por un inductor de 1 H; de o bajan 2 F y 4 Ω, y una fuente 3u(t) A entra en o.
Sin energía inicial. Nodo o en s, con Vs = 10/(s + 1):

    (Vs − Vo)/s + 3/s = 2s·Vo + Vo/4   →   Vo·(2s² + s/4 + 1) = Vs + 3 = (3s + 13)/(s + 1)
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
    num = [3.0, 13.0]  # Vo(s) = (3s + 13)/[(s + 1)(2s² + 0.25s + 1)]
    den = np.polymul([1.0, 1.0], [2.0, 0.25, 1.0])
    return {
        'Vo(s) [V·s]': r'$\frac{1.5s + 6.5}{(s + 1)(s^{2} + 0.125s + 0.5)}$',
        'vo(t) [V]': r'$3.636e^{-t} - e^{-0.0625t}(3.636\cos(0.7043t) - 6.97\sin(0.7043t))$',
        'vo(1 s) [V]': inversa(num, den, 1.0),
        'vo(3 s) [V]': inversa(num, den, 3.0),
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
