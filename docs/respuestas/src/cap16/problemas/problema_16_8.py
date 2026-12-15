"""Problema 16.8 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): capacitor cargado entre dos escalones.

Las fuentes 3u(t) V y 4u(t) V llegan al nodo o, cada una por 1 Ω; de o baja un capacitor de 0.5 F con vo(0) = −1 V.
Con el modelo en paralelo del capacitor (corriente C·vo(0) = −0.5 A·s), el nodo o en s da

    (3/s − Vo) + (4/s − Vo) = 0.5s·Vo + 0.5   →   Vo(s) = (14 − s)/[s(s + 4)]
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
    num = [-1.0, 14.0]  # Vo(s) = (14 − s)/[s(s + 4)]
    den = np.polymul([1.0, 0.0], [1.0, 4.0])
    return {
        'Vo(s) [V·s]': r'$\frac{-s + 14}{s(s + 4)}$',
        'vo(t) [V]': '$3.5 - 4.5e^{-4t}$',
        'vo(0.1 s) [V]': inversa(num, den, 0.1),
        'vo(0.5 s) [V]': inversa(num, den, 0.5),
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
