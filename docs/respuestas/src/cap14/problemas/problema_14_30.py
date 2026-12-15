"""Problema 14.30 (Alexander y Sadiku, 3.ª ed., sección 14.5): bobina con pérdidas en resonancia a 15 kHz.

Una bobina de 10 mH y 20 Ω en serie con un capacitor, alimentada con 120 V eficaces, resuena en 15 kHz. En la
resonancia las reactancias se anulan: C = 1/(ω0²L), la corriente es I = V/R y Q = ω0L/R, con ω0 = 2π·15 kHz.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L, R, V = 0.01, 20.0, 120.0
    omega0 = 2 * math.pi * 15e3
    return {'C [F]': 1 / (omega0**2 * L), 'I [A eficaces]': V / R, 'Q': omega0 * L / R}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
