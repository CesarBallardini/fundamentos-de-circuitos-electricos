"""Problema de práctica 9.1 (Alexander y Sadiku, 3.ª ed., sección 9.2, p. 375): los parámetros de una senoide.

5 sen(4πt − 60°): amplitud 5, fase −60° (del seno), ω = 4π rad/s, T = 2π/ω y f = 1/T. En coseno,
sen x = cos(x − 90°) da 5 cos(4πt − 150°).

Respuesta del libro: 5, −60°, 12.57 rad/s, 0.5 s, 2 Hz.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    omega = 4 * math.pi
    T = 2 * math.pi / omega
    return {
        'amplitud': 5.0,
        'φ [°]': -60.0,
        'ω [rad/s]': omega,
        'T [s]': T,
        'f [Hz]': 1 / T,
        'φ en coseno [°]': -60.0 - 90.0,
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
