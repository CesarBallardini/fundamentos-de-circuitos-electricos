"""Problema 14.99 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): resonancia desde las reactancias.

Circuito en serie con R = 100 Ω, XC = 5 kΩ y XL = 300 Ω en 2 MHz. XL crece con f y XC baja con 1/f: se igualan en
f0 = f·√(XC/XL). L = XL/ω y B = R/L.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    f, R, XC, XL = 2e6, 100.0, 5000.0, 300.0
    L = XL / (2 * math.pi * f)
    return {'f0 [Hz]': f * math.sqrt(XC / XL), 'B [rad/s]': R / L, 'B [Hz]': R / L / (2 * math.pi)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
