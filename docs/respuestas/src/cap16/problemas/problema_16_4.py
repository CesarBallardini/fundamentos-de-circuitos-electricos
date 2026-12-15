"""Problema 16.4 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): impulso de tensión y fuente controlada.

La fuente 5δ(t) V alimenta el nodo o a través de 2 Ω (corriente i); de o bajan 1 F y una fuente de corriente
controlada que inyecta 4i en o desde un resistor de 1 Ω a tierra. Nodo o en s, con i = (5 − Vo)/2:

    i + 4i = s·Vo   →   Vo(s) = 12.5/(s + 2.5)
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
    num = [12.5]  # Vo(s) = 12.5/(s + 2.5)
    den = [1.0, 2.5]
    return {
        'Vo(s) [V·s]': r'$\frac{12.5}{s + 2.5}$',
        'vo(t) [V]': '$12.5e^{-2.5t}$',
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
