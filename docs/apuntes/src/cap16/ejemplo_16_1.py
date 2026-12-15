"""Ejemplo 16.1 (Alexander y Sadiku, 3.ª ed., sección 16.2, p. 719): un RLC con escalón, por fracciones parciales.

Un escalón u(t) V llega por 1 Ω a un nodo con un capacitor de 1/3 F a tierra; de ese nodo salen 5 Ω y un inductor
de 1 H a tierra, sobre el que se mide vo. Condiciones iniciales nulas. En s, el escalón es 1/s, el capacitor 3/s y
el inductor s; el nodo superior (el libro usa mallas, con el mismo resultado) da

    (1/s − Va)/1 = Va·s/3 + Va/(s + 5),   Vo = Va·s/(s + 5)   →   Vo(s) = 3/(s² + 8s + 18)

Los polos son −4 ± j√2; el residuo K del polo −4 + j√2 es imaginario puro, y vo = 2|K|·e^(−4t)·sen(√2·t).

Respuesta del libro: vo(t) = (3/√2)e^(−4t) sen √2t V, es decir 2.121e^(−4t) sen 1.414t V.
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


def residuo(num, den, p):
    """Residuo de N(s)/D(s) en un polo simple p: N(p)/D′(p)."""
    return complex(np.polyval(num, p) / np.polyval(np.polyder(den), p))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    num = [3.0]  # Vo(s) = 3/(s² + 8s + 18)
    den = [1.0, 8.0, 18.0]
    p = max(np.roots(den), key=lambda z: z.imag)  # el polo −4 + j√2
    K = residuo(num, den, p)
    return {
        'alfa [1/s]': float(-p.real),
        'omega [rad/s]': float(p.imag),
        'amplitud [V]': 2 * abs(K),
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
