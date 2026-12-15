"""Problema 6.68 (Alexander y Sadiku, 3.ª ed., sección 6.6): tiempo hasta la saturación de un integrador.

Integrador con R = 50 kΩ y C = 100 µF, entrada de 10 V cd desde t = 0 y saturación en ±12 V. vo = −(10/RC)t =
−2t V llega a −12 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    pendiente = -10 / (50e3 * 100e-6)  # V/s
    return {'t saturación [s]': -12 / pendiente}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
