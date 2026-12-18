"""Problema 11.86 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): impedancia interna para una antena.

Una antena de 75 Ω en serie con 4 µH a 4.12 MHz recibe la máxima potencia si la impedancia interna del
receptor es la conjugada de la suya: Zint = 75 − jωL. Esa reactancia negativa equivale, a esa frecuencia, a un
capacitor C = 1/(ω|X|).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 2 * math.pi * 4.12e6  # rad/s
    Z_antena = 75 + 1j * omega * 4e-6
    Zint = Z_antena.conjugate()
    return {'Zint [Ω]': Zint, 'C equivalente [F]': -1 / (omega * Zint.imag)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
