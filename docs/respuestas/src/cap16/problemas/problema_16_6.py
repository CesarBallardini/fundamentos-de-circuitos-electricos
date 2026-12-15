"""Problema 16.6 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): descarga de un capacitor cargado por la fuente.

Antes de la conmutación, la fuente de 20 V cargó el capacitor de 100 mF: v(0) = 20 V. Para t > 0 el capacitor se
descarga sobre 10 Ω. Con el modelo en paralelo (fuente C·v(0) = 2 A·s):

    V·(0.1s + 1/10) = 2   →   V(s) = 20/(s + 1)
"""

import cmath
import math
import sys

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
    C, R, v0 = 0.1, 10.0, 20.0
    num = [C * v0]  # V(s) = C·v0/(C·s + 1/R)
    den = [C, 1.0 / R]
    return {
        'V(s) [V·s]': r'$\frac{20}{s + 1}$',
        'v(t) [V]': '$20e^{-t}$',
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
