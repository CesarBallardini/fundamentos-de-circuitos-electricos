"""Problema 16.19 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuente 2i y dos condiciones iniciales.

La fuente 4e^(−2t) V llega por 2 Ω al nodo a; de a baja un inductor de 1 H con i(0) = 1 A (hacia abajo); entre a
(−) y b (+) hay una fuente controlada 2i, y de b baja un capacitor de 1 F con v(0) = 2 V. Con Va = s·I − 1 y
Vb = Va + 2I, la LCK en a, (Vs − Va)/2 = I + (s·Vb − 2), da

    I = (Vs + 2s + 5)/(2s² + 5s + 2)   →   Vo = Vb = (s + 2)·I − 1 = (Vs + 4)/(2s + 1)

Con Vs = 4/(s + 2): Vo(s) = (4s + 12)/[(s + 2)(2s + 1)].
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
    num = [4.0, 12.0]  # Vo(s) = (4s + 12)/[(s + 2)(2s + 1)]
    den = np.polymul([1.0, 2.0], [2.0, 1.0])
    return {
        'Vo(s) [V·s]': r'$\frac{2s + 6}{(s + 0.5)(s + 2)}$',
        'vo(t) [V]': '$3.333e^{-0.5t} - 1.333e^{-2t}$',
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
