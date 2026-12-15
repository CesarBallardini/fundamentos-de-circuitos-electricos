"""Problema 16.11 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): corrientes de malla de una red RL.

La fuente 10u(t) V alimenta la malla 1 (1 Ω y un inductor de 1/4 H compartido); la malla 2 tiene 4 Ω y 1 H.
Ambas corrientes en sentido horario, sin energía inicial. Mallas en s:

    (1 + s/4)·I1 − (s/4)·I2 = 10/s          −(s/4)·I1 + (4 + 5s/4)·I2 = 0

El determinante es (s² + 9s + 16)/4, y por Cramer I1 = 10(5s + 16)/[s(s² + 9s + 16)] e I2 = 10/(s² + 9s + 16).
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
    den2 = [1.0, 9.0, 16.0]  # 4·det de la matriz de mallas
    num1, den1 = 10 * np.array([5.0, 16.0]), np.polymul([1.0, 0.0], den2)  # I1(s)
    num2 = [10.0]  # I2(s) = 10/(s² + 9s + 16)
    return {
        'I1(s) [A·s]': r'$\frac{50s + 160}{s(s + 2.438)(s + 6.562)}$',
        'I2(s) [A·s]': r'$\frac{10}{(s + 2.438)(s + 6.562)}$',
        'i1(t) [A]': '$10 - 3.787e^{-2.438t} - 6.213e^{-6.562t}$',
        'i1(0.5 s) [A]': inversa(num1, den1, 0.5),
        'i2(t) [A]': '$2.425e^{-2.438t} - 2.425e^{-6.562t}$',
        'i2(0.5 s) [A]': inversa(num2, den2, 0.5),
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
