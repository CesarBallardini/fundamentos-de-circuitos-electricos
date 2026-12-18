"""Problema 16.23 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): RLC paralelo con dos condiciones iniciales.

Un RLC paralelo: la fuente 4u(t) A, 10 Ω, 4 H con i(0) = −2 A y 1/80 F con v(0) = 5 V. Con el modelo en paralelo
de cada elemento, el nodo en s da

    4/s = V/10 + [V/(4s) − 2/s] + (s·V/80 − 5/80)   →   V(s) = (5s + 480)/(s² + 8s + 20)

y la corriente del inductor es I = V/(4s) − 2/s = −(8s² + 59s − 320)/[4s(s² + 8s + 20)].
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
    car = [1.0, 8.0, 20.0]  # s² + 8s + 20: polos −4 ± j2
    num_v, den_v = [5.0, 480.0], car  # V(s)
    num_i, den_i = [-8.0, -59.0, 320.0], np.polymul([4.0, 0.0], car)  # I(s)
    return {
        'V(s) [V·s]': r'$\frac{5s + 480}{s^{2} + 8s + 20}$',
        'I(s) [A·s]': r'$\frac{-2s^{2} - 14.75s + 80}{s(s^{2} + 8s + 20)}$',
        'v(t) [V]': r'$e^{-4t}(5\cos(2t) + 230\sin(2t))$',
        'v(0.1 s) [V]': inversa(num_v, den_v, 0.1),
        'i(t) [A]': r'$4 - e^{-4t}(6\cos(2t) + 11.37\sin(2t))$',
        'i(0.1 s) [A]': inversa(num_i, den_i, 0.1),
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
