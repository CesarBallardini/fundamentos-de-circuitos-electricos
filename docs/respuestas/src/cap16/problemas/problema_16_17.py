"""Problema 16.17 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): puente con una fuente de tensión flotante.

La fuente 2e^(−t) V está entre los nodos p (+) y q; de p y de q baja 1 Ω a tierra; un capacitor de 1 F va de p a m,
la fuente 4u(t) A entra en m y un inductor de 1 H (io) va de m a q. Sin energía inicial.
El supernodo p–q da Vp + Vq = 4/s, y con Vp − Vq = E = 2/(s + 1) el nodo m da

    Vm − Vq = (s²·E + 4)/(s² + 1)   →   Io = (Vm − Vq)/s = (2s² + 4s + 4)/[s(s + 1)(s² + 1)]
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
    num = [2.0, 4.0, 4.0]  # Io(s) = (2s² + 4s + 4)/[s(s + 1)(s² + 1)]
    den = np.polymul(np.polymul([1.0, 0.0], [1.0, 1.0]), [1.0, 0.0, 1.0])
    return {
        'Io(s) [A·s]': r'$\frac{2s^{2} + 4s + 4}{s(s + 1)(s^{2} + 1)}$',
        'io(t) [A]': r'$4 - e^{-t} - 3\cos(t) + \sin(t)$',
        'io(0.5 s) [A]': inversa(num, den, 0.5),
        'io(2 s) [A]': inversa(num, den, 2.0),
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
