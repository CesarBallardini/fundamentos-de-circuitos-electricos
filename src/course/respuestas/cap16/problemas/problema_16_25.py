"""Problema 16.25 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): RLC serie con fuente coseno y C cargado.

La fuente 2cos 4t V se conecta en t = 0 a 6 Ω, 1 H y 1/9 F en serie; el capacitor tiene v(0) = 2 V y el inductor
no lleva corriente. Con el modelo en serie del capacitor y Vs = 2s/(s² + 16):

    I = (Vs − 2/s)/(6 + s + 9/s),   V = 9I/s + 2/s = (9Vs + 2s + 12)/(s + 3)²

    V(s) = (2s³ + 12s² + 50s + 192)/[(s + 3)²(s² + 16)]: un polo doble en −3 y el par ±j4 de la fuente.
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
    num = [2.0, 12.0, 50.0, 192.0]  # V(s) = (2s³ + 12s² + 50s + 192)/[(s + 3)²(s² + 16)]
    den = np.polymul(np.polymul([1.0, 3.0], [1.0, 3.0]), [1.0, 0.0, 16.0])
    return {
        'V(s) [V·s]': r'$\frac{2s^{3} + 12s^{2} + 50s + 192}{(s + 3)^{2}(s^{2} + 16)}$',
        'v(t) [V]': r'$2.202e^{-3t} + 3.84te^{-3t} - 0.2016\cos(4t) + 0.6912\sin(4t)$',
        'v(0.5 s) [V]': inversa(num, den, 0.5),
        'v(2 s) [V]': inversa(num, den, 2.0),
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
