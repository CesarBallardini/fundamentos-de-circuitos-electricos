"""Problema 16.20 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuente exponencial y condiciones iniciales.

La fuente e^(−t) A entra en el nodo a; de a bajan 1 Ω y, por un capacitor de 1 F con vx(0) = 2 V (+ en a), el
nodo b, del que bajan 1 Ω y un inductor de 1 H con i(0) = 1 A. Con la corriente del capacitor s(Va − Vb) − 2 y la
del inductor (Vb + 1)/s:

    a: Is = Va + s(Va − Vb) − 2          b: s(Va − Vb) − 2 = Vb + (Vb + 1)/s

Eliminando Va, Vo = Vb = (s²·Is − 3s − 1)/(2s² + 2s + 1), y con Is = 1/(s + 1),
Vo(s) = −(2s² + 4s + 1)/[(s + 1)(2s² + 2s + 1)].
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
    num = [-2.0, -4.0, -1.0]  # Vo(s) = −(2s² + 4s + 1)/[(s + 1)(2s² + 2s + 1)]
    den = np.polymul([1.0, 1.0], [2.0, 2.0, 1.0])
    return {
        'Vo(s) [V·s]': r'$\frac{-s^{2} - 2s - 0.5}{(s + 1)(s^{2} + s + 0.5)}$',
        'vo(t) [V]': r'$e^{-t} - 2e^{-0.5t}\cos(0.5t)$',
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
