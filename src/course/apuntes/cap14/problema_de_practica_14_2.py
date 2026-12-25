"""Problema de práctica 14.2 (Alexander y Sadiku, 3.ª ed., sección 14.2, p. 617): una impedancia, ceros y polos.

Figura 14.7: entre los bornes de la fuente, de tensión vo y corriente ii, hay dos ramas en paralelo: 5 Ω en serie
con 0.1 F y 3 Ω en serie con 2 H. Vo/Ii es la impedancia de entrada, el paralelo de Z1 = 5 + 10/s = 5(s + 2)/s y
Z2 = 3 + 2s, con s = jω: Z1Z2/(Z1 + Z2) = 5(s + 2)(2s + 3)/(2s² + 8s + 10) = 5(s + 2)(s + 1.5)/(s² + 4s + 5).
Los coeficientes van del de mayor grado al independiente; el valor en s = j es la comprobación por impedancias.

Respuesta del libro: 5(s + 2)(s + 1.5)/(s² + 4s + 5); ceros en −2 y −1.5; polos en −2 ± j.
"""

import cmath
import math
import sys

import numpy as np


def raices(a, b, c):
    """Raíces de as² + bs + c, reales o complejas: primero la de +√, después la de −√."""
    raiz = cmath.sqrt(b * b - 4 * a * c)
    r = [(-b + raiz) / (2 * a), (-b - raiz) / (2 * a)]
    return [x.real if x.imag == 0 else x for x in r]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    num = 5 * np.polymul([1.0, 2.0], [1.0, 1.5])  # 5(s + 2)(s + 1.5)
    den = np.array([1.0, 4.0, 5.0])  # (5s + 10 + 2s² + 3s)/2
    z1 = 5 + 1 / (0.1j)  # en s = j, es decir ω = 1 rad/s
    z2 = 3 + 2j
    z = z1 * z2 / (z1 + z2)
    return {
        'numerador': [float(x) for x in num],
        'denominador': [float(x) for x in den],
        'ceros': raices(*num),
        'polos': raices(*den),
        'Vo/Ii en 1 rad/s, módulo [Ω]': abs(z),
        'Vo/Ii en 1 rad/s, fase [°]': math.degrees(cmath.phase(z)),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()
