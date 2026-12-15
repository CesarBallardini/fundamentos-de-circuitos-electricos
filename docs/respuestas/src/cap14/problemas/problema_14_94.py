"""Problema 14.94 (Alexander y Sadiku, 3.ª ed., sección 14.12): pasaaltas RC con la mayor frecuencia de corte.

Con 10 pF, 30 pF, 1.8 kΩ y 3.3 kΩ disponibles, fc = 1/(2πRC) es máxima con el menor RC: los resistores en
paralelo (el menor R) y los capacitores en serie (el menor C).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 1.8e3 * 3.3e3 / (1.8e3 + 3.3e3)
    C = 10e-12 * 30e-12 / (10e-12 + 30e-12)
    return {'R [Ω]': R, 'C [F]': C, 'fc [Hz]': 1 / (2 * math.pi * R * C)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
