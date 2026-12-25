"""Problema de práctica 14.11 (Alexander y Sadiku, 3.ª ed., sección 14.7, p. 642): un pasabanda de alta Q.

Pasabanda RLC en serie con la salida en R = 20 kΩ (figura 14.35), con frecuencias de corte de 20.1 y 20.3 kHz.
B = 2π(f2 − f1) = R/L da L; la frecuencia central de un RLC en serie es la media geométrica de las de media
potencia, ω0 = √(ω1ω2), y da C = 1/(ω0²L); Q = ω0/B. Comprobación: las frecuencias de media potencia exactas de
los elementos hallados, ω1,2 = ∓R/2L + √((R/2L)² + 1/LC).

Respuesta del libro: L = 15.92 H, C = 3.9 pF, Q = 101.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, f1, f2 = 20e3, 20.1e3, 20.3e3
    B = 2 * math.pi * (f2 - f1)
    L = R / B
    omega0 = 2 * math.pi * math.sqrt(f1 * f2)
    C = 1 / (omega0**2 * L)
    raiz = math.sqrt((R / (2 * L)) ** 2 + 1 / (L * C))
    return {
        'L [H]': L,
        'C [pF]': C * 1e12,
        'Q': omega0 / B,
        'f1 con L y C [kHz]': (raiz - R / (2 * L)) / (2 * math.pi) / 1e3,
        'f2 con L y C [kHz]': (raiz + R / (2 * L)) / (2 * math.pi) / 1e3,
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
