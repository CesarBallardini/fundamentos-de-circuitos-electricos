"""Problema 9.59 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia de entrada a 10 rad/s.

0.5 H en paralelo con la rama 1/4 F + 5 Ω: el paralelo de j5 Ω y 5 − j0.4 Ω.
"""

import cmath
import math
import sys


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 10.0
    return {'Zen [Ω]': par(1j * omega * 0.5, 1 / (1j * omega * 0.25) + 5)}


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
