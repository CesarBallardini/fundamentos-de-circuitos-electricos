"""Problema 16.7 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuentes escalón de tensión y de corriente.

La fuente 2u(t) V llega por 1 Ω al nodo a; de a bajan 1 H y, por 1 Ω, el nodo o, con 0.5 F a tierra y una fuente
u(t) A que entra en o. Sin energía inicial. Nodos en s:

    a: 2/s − Va = Va/s + (Va − Vo)          o: (Va − Vo) + 1/s = 0.5s·Vo

Despejando Va de la segunda y reemplazando en la primera, Vo(s) = (4s + 1)/[s(s² + 1.5s + 1)].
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
    num = [4.0, 1.0]  # Vo(s) = (4s + 1)/[s(s² + 1.5s + 1)]
    den = np.polymul([1.0, 0.0], [1.0, 1.5, 1.0])
    return {
        'Vo(s) [V·s]': r'$\frac{4s + 1}{s(s^{2} + 1.5s + 1)}$',
        'vo(t) [V]': r'$1 - e^{-0.75t}(\cos(0.6614t) - 4.914\sin(0.6614t))$',
        'vo(0.5 s) [V]': inversa(num, den, 0.5),
        'vo(2 s) [V]': inversa(num, den, 2.0),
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
