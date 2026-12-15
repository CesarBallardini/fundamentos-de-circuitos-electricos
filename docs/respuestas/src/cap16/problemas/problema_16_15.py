"""Problema 16.15 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuente controlada por la tensión de 10 Ω.

Una fuente de tensión controlada 3Vx (+ arriba) llega al nodo a por un inductor de 0.25 H; de a bajan 0.2 F y un
resistor de 10 Ω hacia el nodo b, donde está la fuente 5e^(−2t) V; Vx = Va − Vb. Sin energía inicial. Nodo a:

    (3Vx − Va)/(0.25s) = 0.2s·Va + Vx/10, con Va = Vx + Vb   →   Vx = −Vb·(s² + 20)/(s² + 0.5s − 40)

Con Vb = 5/(s + 2), Vx(s) = −5(s² + 20)/[(s + 2)(s² + 0.5s − 40)]. Un polo en +6.079: la red es inestable.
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
    num = -5 * np.array([1.0, 0.0, 20.0])  # Vx(s) = −5(s² + 20)/[(s + 2)(s² + 0.5s − 40)]
    den = np.polymul([1.0, 2.0], [1.0, 0.5, -40.0])
    return {
        'Vx(s) [V·s]': r'$\frac{-5s^{2} - 100}{(s + 2)(s - 6.079)(s + 6.579)}$',
        'vx(t) [V]': '$-2.785e^{6.079t} + 3.243e^{-2t} - 5.459e^{-6.579t}$',
        'vx(0.2 s) [V]': inversa(num, den, 0.2),
        'vx(0.5 s) [V]': inversa(num, den, 0.5),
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
