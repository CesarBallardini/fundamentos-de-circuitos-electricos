"""Problema 16.1 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): corriente de un RLC serie ante un escalón.

Un escalón unitario de tensión alimenta un lazo serie de 1 Ω, 1 F y 1 H, sin energía inicial; i es la corriente
del lazo. En s, el escalón es 1/s, el capacitor 1/s y el inductor s:

    (1 + 1/s + s)·I = 1/s   →   I(s) = 1/(s² + s + 1)

Los polos son −0.5 ± j0.866; i(t) resulta de los residuos de esos polos.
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
    num = [1.0]  # I(s) = 1/(s² + s + 1)
    den = [1.0, 1.0, 1.0]
    return {
        'I(s) [A·s]': r'$\frac{1}{s^{2} + s + 1}$',
        'i(t) [A]': r'$1.155e^{-0.5t}\sin(0.866t)$',
        'i(1 s) [A]': inversa(num, den, 1.0),
        'i(2 s) [A]': inversa(num, den, 2.0),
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
