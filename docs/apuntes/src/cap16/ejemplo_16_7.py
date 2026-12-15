"""Ejemplo 16.7 (Alexander y Sadiku, 3.ª ed., sección 16.4, p. 727): respuesta al impulso de una H(s) impropia.

La entrada e^(−t)u(t) produce la salida 10e^(−t)cos 4t·u(t). Con X = 1/(s + 1) e Y = 10(s + 1)/[(s + 1)² + 16]:

    H(s) = Y/X = 10(s + 1)²/[(s + 1)² + 16] = 10 − 160/[(s + 1)² + 16]

El numerador y el denominador tienen el mismo grado: residue da la parte entera (10, un impulso 10δ(t)) y los
residuos del par −1 ± j4. El valor numérico es el de la parte regular de h.

Respuesta del libro: h(t) = 10δ(t) − 40e^(−t) sen 4t·u(t).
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
    """Las magnitudes pedidas, con la unidad en la clave."""
    num = 10.0 * np.polymul([1.0, 1.0], [1.0, 1.0])  # H(s) = 10(s + 1)²/[(s + 1)² + 16]
    den = np.polyadd(np.polymul([1.0, 1.0], [1.0, 1.0]), [16.0])
    _, _, k = residue(num, den)  # k: la parte entera de H, el coeficiente del impulso
    return {
        'coeficiente de δ(t)': float(k[0]),
        'h(0.5 s) [1/s]': inversa(num, den, 0.5),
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
