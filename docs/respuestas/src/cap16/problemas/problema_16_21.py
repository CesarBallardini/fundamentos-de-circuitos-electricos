"""Problema 16.21 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): filtro en pi ante un escalón de corriente.

La fuente 10u(t) A, con 1 Ω en serie (que no influye), entra en el nodo a; de a bajan 0.5 F y un inductor de 1 H
lleva al nodo b, del que bajan 2 Ω y 1 F. Sin energía inicial. Con Zb = 2 ∥ 1/s = 2/(2s + 1), el divisor de
corriente da la corriente del inductor, IL = Is/[0.5s(s + Zb) + 1], y Vo = IL·Zb:

    Vo(s) = (10/s)·2/[0.5s(2s² + s + 2) + 2s + 1] = 20/[s(s³ + 0.5s² + 3s + 1)]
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
    num = [20.0]  # Vo(s) = 20/[s(s³ + 0.5s² + 3s + 1)]
    den = np.polymul([1.0, 0.0], [1.0, 0.5, 3.0, 1.0])
    return {
        'Vo(s) [V·s]': r'$\frac{20}{s(s + 0.3395)(s^{2} + 0.1605s + 2.946)}$',
        'vo(t) [V]': r'$20 - 19.6e^{-0.3395t} - e^{-0.08025t}(0.4043\cos(1.714t) + 3.899\sin(1.714t))$',
        'vo(1 s) [V]': inversa(num, den, 1.0),
        'vo(5 s) [V]': inversa(num, den, 5.0),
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
