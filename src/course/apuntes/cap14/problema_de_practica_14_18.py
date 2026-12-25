"""Problema de práctica 14.18 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 661): el pasabanda BP6 de 1336 Hz.

Como en el ejemplo 14.18: RLC en serie con la salida en R = 600 Ω (figura 14.35), centrado en el tono de 1336 Hz y
con media potencia en los tonos vecinos del grupo alto, 1209 y 1477 Hz. B = 2π(f2 − f1), L = R/B y
C = 1/(4π²f0²L). Comprobación: la resonancia y las frecuencias de media potencia exactas de los elementos hallados.

Respuesta del libro: L = 0.356 H, C = 39.83 nF.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, f1, f2, f0 = 600.0, 1209.0, 1477.0, 1336.0
    B = 2 * math.pi * (f2 - f1)
    L = R / B
    C = 1 / (4 * math.pi**2 * f0**2 * L)
    raiz = math.sqrt((R / (2 * L)) ** 2 + 1 / (L * C))
    return {
        'B [rad/s]': B,
        'L [H]': L,
        'C [nF]': C * 1e9,
        'f0 con L y C [Hz]': 1 / (2 * math.pi * math.sqrt(L * C)),
        'f1 con L y C [Hz]': (raiz - R / (2 * L)) / (2 * math.pi),
        'f2 con L y C [Hz]': (raiz + R / (2 * L)) / (2 * math.pi),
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
