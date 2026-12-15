"""Problema 16.26 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): integrador con pérdidas ante una exponencial.

Un inversor: la fuente vs = 3e^(−5t) V entra por 20 kΩ a la entrada inversora; la realimentación es 10 kΩ en
paralelo con 50 µF; la entrada no inversora está a tierra. Con el amplificador ideal y el capacitor descargado:

    Vo/Vs = −Zf/R1,  Zf = Rf/(1 + s·Rf·C) = 10⁴/(1 + 0.5s)   →   Vo/Vs = −1/(s + 2)

    Vo(s) = −3/[(s + 2)(s + 5)]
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
    R1, Rf, C = 20e3, 10e3, 50e-6
    num = [-3.0 * Rf / R1]  # Vo = −(Rf/R1)/(1 + s·Rf·C)·3/(s + 5)
    den = np.polymul([Rf * C, 1.0], [1.0, 5.0])
    return {
        'Vo(s) [V·s]': r'$-\frac{3}{(s + 2)(s + 5)}$',
        'vo(t) [V]': '$-e^{-2t} + e^{-5t}$',
        'vo(0.2 s) [V]': inversa(num, den, 0.2),
        'vo(1 s) [V]': inversa(num, den, 1.0),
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
