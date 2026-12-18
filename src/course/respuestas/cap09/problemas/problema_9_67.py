"""Problema 9.67 (Alexander y Sadiku, 3.ª ed., sección 9.7): admitancias de entrada de dos redes.

A 1 krad/s: a) 60 Ω en serie con 20 mH ∥ (60 Ω + 12.5 µF); b) 20 µF en serie con 30 Ω ∥ 60 Ω ∥
(40 Ω + 10 mH). En b) el 60 Ω diagonal va a la esquina inferior derecha, que es la referencia: queda en paralelo con
el 30 Ω. Yen = 1/Zen.
"""

import cmath
import math
import sys


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 1e3
    Za = 60 + par(1j * omega * 20e-3, 60 + 1 / (1j * omega * 12.5e-6))
    Zb = 1 / (1j * omega * 20e-6) + par(30, 60, 40 + 1j * omega * 10e-3)
    return {'a) Yen [S]': 1 / Za, 'b) Yen [S]': 1 / Zb}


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
