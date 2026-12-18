"""Problema 16.30 (Alexander y Sadiku, 3.ª ed., sección 16.4): salida de un sistema impropio ante una exponencial.

H(s) = s²/(3s + 1) y la entrada es 4e^(−t/3), así que X(s) = 4/(s + 1/3) y

    Y(s) = H·X = 4s²/[(3s + 1)(s + 1/3)] = (4/3)s²/(s + 1/3)²

El numerador tiene el mismo grado que el denominador: la división deja la constante 4/3, que es un impulso
(4/3)δ(t), y el resto se invierte con el polo doble. Los valores son de la parte regular, sin el impulso.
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
    num = [4.0, 0.0, 0.0]  # Y(s) = 4s²/[(3s + 1)(s + 1/3)]
    den = np.polymul([3.0, 1.0], [1.0, 1.0 / 3.0])
    return {
        'Y(s)': r'$\frac{1.333s^{2}}{(s + 0.3333)^{2}}$',
        'y(t)': r'$1.333\delta(t) - 0.8889e^{-0.3333t} + 0.1481te^{-0.3333t}$',
        'y(1 s)': inversa(num, den, 1.0),
        'y(3 s)': inversa(num, den, 3.0),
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
