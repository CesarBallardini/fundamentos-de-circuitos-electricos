"""Problema 16.16 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuente que se apaga y otra que se enciende.

Para t > 0 la fuente 3u(−t) V vale cero y la fuente 5e^(−2t) V llega por 2 Ω al nodo a. De a sale un capacitor de
1 F hacia una fuente controlada 0.5vo (vo = Va − Vb), un resistor de 1 Ω hacia b y, de b (por la fuente apagada),
un inductor de 1 H a tierra con io. Del circuito de cd para t < 0: vC(0) = 2.5 V e io(0) = −1 A.
Con Vm = 0.5(Va − Vb), la corriente del capacitor s(Va − Vm) − 2.5 y Vb = s·Io + 1:

    a: (Vs − Va)/2 = 0.5s(Va + Vb) − 2.5 + (Va − Vb)          b: Va − Vb = (Vb − 1)/s

Resulta Vb = (3s² + 10s + 3)/[(s + 2)(s² + s + 1.5)] e Io = (Vb − 1)/s = (6.5 − s²)/[(s + 2)(s² + s + 1.5)].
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
    num = [-1.0, 0.0, 6.5]  # Io(s) = (6.5 − s²)/[(s + 2)(s² + s + 1.5)]
    den = np.polymul([1.0, 2.0], [1.0, 1.0, 1.5])
    return {
        'Io(s) [A·s]': r'$\frac{-s^{2} + 6.5}{(s + 2)(s^{2} + s + 1.5)}$',
        'io(t) [A]': r'$0.7143e^{-2t} - e^{-0.5t}(1.714\cos(1.118t) - 3.194\sin(1.118t))$',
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
