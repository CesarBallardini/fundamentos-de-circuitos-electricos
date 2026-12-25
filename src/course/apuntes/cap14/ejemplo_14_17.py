"""Ejemplo 14.17 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 659): el capacitor de un sintonizador de AM.

Figura 14.63: el sintonizador es un LC en paralelo con L = 1 µH; resuena en f0 = 1/(2π√(LC)), así que
C = 1/(4π²f0²L). La banda de AM va de 540 a 1600 kHz. Comprobación: la frecuencia de resonancia de cada
capacitor hallado con la bobina, 1/(2π√(LC)).

Respuesta del libro: C varía entre 9.9 nF (en 1600 kHz) y 86.9 nF (en 540 kHz).
"""

import math
import sys


def capacidad(f0, ind):
    """La C que resuena en f0 con la inductancia ind."""
    return 1 / (4 * math.pi**2 * f0**2 * ind)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 1e-6
    c_menor, c_mayor = capacidad(1600e3, L), capacidad(540e3, L)
    return {
        'C en 1600 kHz [nF]': c_menor * 1e9,
        'C en 540 kHz [nF]': c_mayor * 1e9,
        'f0 con la C menor [kHz]': 1 / (2 * math.pi * math.sqrt(L * c_menor)) / 1e3,
        'f0 con la C mayor [kHz]': 1 / (2 * math.pi * math.sqrt(L * c_mayor)) / 1e3,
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
