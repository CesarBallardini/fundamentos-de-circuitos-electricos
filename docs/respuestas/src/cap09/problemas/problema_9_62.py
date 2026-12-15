"""Problema 9.62 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia de entrada con una fuente dependiente.

A 10 krad/s, en serie: 50 Ω (tensión v), 2 mH, una fuente dependiente 2v (la corriente entra por su +) y
1 µF. Con una corriente de prueba I: v = 50I y V = I(50 + j20 − j100) + 2v, así que Zen = V/I.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 1e4
    I_prueba = 1.0
    v = 50 * I_prueba
    V = I_prueba * (50 + 1j * omega * 2e-3 + 1 / (1j * omega * 1e-6)) + 2 * v
    return {'Zen [Ω]': V / I_prueba}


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
