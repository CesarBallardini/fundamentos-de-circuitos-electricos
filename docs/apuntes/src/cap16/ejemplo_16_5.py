"""Ejemplo 16.5 (Alexander y Sadiku, 3.ª ed., sección 16.3, p. 723): el ejemplo 16.4 por superposición.

El circuito en s del ejemplo 16.4 tiene tres fuentes: la entrada 10/s, la del inductor i(0)/s y la del capacitor.
Con una sola encendida por vez, el mismo nodo da tres tensiones con el denominador C·s² + s/R + 1/L:

    v1: Vs/R = 3 → 30/[(s + 1)(s + 2)]     v2: −i(0) = 1 → 10/[(s + 1)(s + 2)]     v3: C·v(0)·s → 5s/[(s + 1)(s + 2)]

La suma de las tres es la tensión del ejemplo 16.4.

Respuesta del libro: v1(t) = (30e^(−t) − 30e^(−2t))u(t) V, v2(t) = (10e^(−t) − 10e^(−2t))u(t) V,
v3(t) = (−5e^(−t) + 10e^(−2t))u(t) V, y la suma (35e^(−t) − 30e^(−2t))u(t) V.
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
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C, Vs, i0, v0 = 10.0 / 3.0, 5.0, 0.1, 10.0, -1.0, 5.0
    den = [C, 1.0 / R, 1.0 / L]
    num1 = [Vs / R]  # sólo la fuente de entrada
    num2 = [-i0]  # sólo la corriente inicial del inductor
    num3 = [C * v0, 0.0]  # sólo la tensión inicial del capacitor
    v1, v2, v3 = (inversa(n, den, 1.0) for n in (num1, num2, num3))
    return {
        'v1(1 s) [V]': v1,
        'v2(1 s) [V]': v2,
        'v3(1 s) [V]': v3,
        'suma (1 s) [V]': v1 + v2 + v3,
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
