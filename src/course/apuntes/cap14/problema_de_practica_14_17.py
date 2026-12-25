"""Problema de práctica 14.17 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 659): el sintonizador de FM.

El sintonizador es un RLC en paralelo con L = 4 µH, como el de la figura 14.63; resuena en f0 = 1/(2π√(LC)), así
que C = 1/(4π²f0²L). La banda de FM va de 88 a 108 MHz. Comprobación: la frecuencia de resonancia de cada
capacitor hallado con la bobina.

Respuesta del libro: de 0.543 pF a 0.818 pF.
"""

import math
import sys


def capacidad(f0, ind):
    """La C que resuena en f0 con la inductancia ind."""
    return 1 / (4 * math.pi**2 * f0**2 * ind)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 4e-6
    c_menor, c_mayor = capacidad(108e6, L), capacidad(88e6, L)
    return {
        'C en 108 MHz [pF]': c_menor * 1e12,
        'C en 88 MHz [pF]': c_mayor * 1e12,
        'f0 con la C menor [MHz]': 1 / (2 * math.pi * math.sqrt(L * c_menor)) / 1e6,
        'f0 con la C mayor [MHz]': 1 / (2 * math.pi * math.sqrt(L * c_mayor)) / 1e6,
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
