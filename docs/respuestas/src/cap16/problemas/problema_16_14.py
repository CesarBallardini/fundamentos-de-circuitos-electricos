"""Problema 16.14 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuente que pasa de 5 V a 15 V en t = 0.

La fuente llega por 1 Ω al nodo a; de a bajan un inductor de 2 H (io) y una rama de 4 Ω y 1/4 F. Para t < 0 la
fuente vale 5 V y el circuito está en cd: io(0) = 5 V/1 Ω = 5 A y el capacitor, sin tensión (el inductor
cortocircuita el nodo). Para t > 0 vale 15 V. Con el modelo en serie del inductor, Va = 2s·Io − 2·5:

    15/s − Va = Io + Va·s/[4(s + 1)]   →   Va = 40(s + 1)/(5s² + 6s + 2)

    Io = (Va + 10)/(2s) = (25s² + 50s + 30)/[s(5s² + 6s + 2)]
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
    num = [25.0, 50.0, 30.0]  # Io(s) = (25s² + 50s + 30)/[s(5s² + 6s + 2)]
    den = np.polymul([1.0, 0.0], [5.0, 6.0, 2.0])
    return {
        'Io(s) [A·s]': r'$\frac{5s^{2} + 10s + 6}{s(s^{2} + 1.2s + 0.4)}$',
        'io(t) [A]': r'$15 - e^{-0.6t}(10\cos(0.2t) + 10\sin(0.2t))$',
        'io(0.5 s) [A]': inversa(num, den, 0.5),
        'io(2 s) [A]': inversa(num, den, 2.0),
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
