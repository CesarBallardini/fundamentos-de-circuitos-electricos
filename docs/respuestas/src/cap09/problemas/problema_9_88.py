"""Problema 9.88 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): una serie a 250 Hz y a 125 Hz.

Serie a 250 Hz: −j20 Ω, j30 Ω, 120 Ω y −j20 Ω. A la mitad de la frecuencia las reactancias inductivas se
reducen a la mitad y las capacitivas se duplican.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    XL, XC = 30.0, 20.0  # a 250 Hz
    return {
        'a) Z [Ω]': 120 + 1j * (XL - 2 * XC),
        'b) Z [Ω]': 120 + 1j * (XL / 2 - 2 * (2 * XC)),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
