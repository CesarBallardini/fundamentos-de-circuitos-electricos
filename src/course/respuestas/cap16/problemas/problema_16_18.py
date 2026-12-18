"""Problema 16.18 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): pulso rectangular sobre un filtro LC.

El pulso de 3 V entre 0 y 1 s es vs = 3u(t) − 3u(t − 1), así que Vs(s) = 3(1 − e^(−s))/s. Llega al nodo o por un
inductor de 1 H; de o bajan 1 F y 2 Ω. Sin energía inicial. Con Zp = 2 ∥ 1/s = 2/(2s + 1):

    H = Zp/(s + Zp) = 1/(s² + 0.5s + 1)   →   Vo(s) = F(s)·(1 − e^(−s)), F(s) = 3/[s(s² + 0.5s + 1)]

El término con e^(−s) es f(t) retardada 1 s: vo(t) = f(t) − f(t − 1)u(t − 1).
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
    num = [3.0]  # F(s) = 3/[s(s² + 0.5s + 1)]
    den = np.polymul([1.0, 0.0], [1.0, 0.5, 1.0])

    def vo(t):
        """La salida: f(t) − f(t − 1)·u(t − 1)."""
        return inversa(num, den, t) - (inversa(num, den, t - 1.0) if t >= 1.0 else 0.0)

    return {
        'a) Vs(s) [V·s]': r'$\frac{3}{s} - \frac{3}{s}e^{-s}$',
        'b) Vo(s) [V·s]': r'$\frac{3}{s(s^{2} + 0.5s + 1)} - \frac{3}{s(s^{2} + 0.5s + 1)}e^{-s}$',
        'b) vo(t) [V]': (
            r'$[3 - e^{-0.25t}(3\cos(0.9682t) + 0.7746\sin(0.9682t))]\,u(t) + [-3 + e^{-0.25(t - '
            r'1)}(3\cos(0.9682(t - 1)) + 0.7746\sin(0.9682(t - 1)))]\,u(t - 1)$'
        ),
        'b) vo(0.5 s) [V]': vo(0.5),
        'b) vo(2 s) [V]': vo(2.0),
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
