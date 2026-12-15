"""Problema 16.24 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): capacitor cargado que pasa a un inductor.

El capacitor de 10 mF estaba conectado a la fuente de 12 V: v(0) = 12 V. En t = 0 pasa a un inductor de 0.25 H sin
corriente. Con el modelo en paralelo del capacitor:

    V·(0.01s + 1/(0.25s)) = 0.01·12   →   V(s) = 12s/(s² + 400)

Un LC sin pérdidas: la tensión oscila a 20 rad/s.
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
    C, L, v0 = 0.01, 0.25, 12.0
    num = [C * v0, 0.0]  # V(s) = C·v0·s/(C·s² + 1/L)
    den = [C, 0.0, 1.0 / L]
    return {
        'V(s) [V·s]': r'$\frac{12s}{s^{2} + 400}$',
        'v(t) [V]': r'$12\cos(20t)$',
        'v(0.05 s) [V]': inversa(num, den, 0.05),
        'v(0.1 s) [V]': inversa(num, den, 0.1),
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
