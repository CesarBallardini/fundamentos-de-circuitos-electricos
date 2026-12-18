"""Problema 9.80 (Alexander y Sadiku, 3.ª ed., sección 9.8): un desfasador RL con resistor variable.

R variable (0 a 100 Ω) y 50 Ω en serie; salida en 200 mH; 120 V a 60 Hz. Divisor de tensión
Vo = Vi·jωL/(R + 50 + jωL): a) con R = 100 Ω; b) con R = 0; c) el adelanto, 90° − arctan(ωL/(R + 50)), vale 45° cuando
R + 50 = ωL.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    X = 2 * math.pi * 60 * 0.2  # ωL
    return {
        'a) Vo [V]': 120 * 1j * X / (150 + 1j * X),
        'b) Vo [V]': 120 * 1j * X / (50 + 1j * X),
        'c) R [Ω]': X - 50,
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
