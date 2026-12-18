"""Problema 14.40 (Alexander y Sadiku, 3.ª ed., sección 14.6): diseño de un resonante en paralelo de 86 a 90 kHz.

Un resonante en paralelo con R = 2 kΩ y frecuencias de media potencia de 86 y 90 kHz. B = ω2 − ω1 = 1/RC da C;
ω0 = √(ω1ω2) da L = 1/(ω0²C), y Q = ω0/B.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    f1, f2, R = 86e3, 90e3, 2e3
    B = 2 * math.pi * (f2 - f1)
    C = 1 / (R * B)
    omega0 = math.sqrt(2 * math.pi * f1 * 2 * math.pi * f2)
    return {
        'C [F]': C,
        'L [H]': 1 / (omega0**2 * C),
        'f0 [Hz]': omega0 / (2 * math.pi),
        'B [rad/s]': B,
        'Q': omega0 / B,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
