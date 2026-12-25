"""Problema de práctica 14.19 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 663): una red de separación de 8 Ω.

Figura 14.66: altavoces de R1 = R2 = 8 Ω y C = 10 µF. El cruce es el corte del pasaaltas, ωc = 1/(R1C); la bobina
que pone el corte del pasabajas en la misma frecuencia es L = R2/ωc = R1R2C. Comprobación: el corte de cada rama
con los elementos hallados.

Respuesta del libro: L = 0.64 mH, fc = 1.989 kHz.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1 = R2 = 8.0
    C = 10e-6
    omega_c = 1 / (R1 * C)
    L = R2 / omega_c
    return {
        'L [mH]': L * 1e3,
        'fc [kHz]': omega_c / (2 * math.pi) / 1e3,
        'fc del pasabajas [kHz]': R2 / (2 * math.pi * L) / 1e3,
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
