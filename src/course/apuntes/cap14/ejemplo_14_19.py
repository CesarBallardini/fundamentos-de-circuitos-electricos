"""Ejemplo 14.19 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 662): una red de separación para dos altavoces.

Figura 14.66: el altavoz de agudos (R1 = 6 Ω) recibe la señal por un capacitor, un pasaaltas con
ωc = 1/(R1C); el de graves (R2 = 6 Ω), por una bobina, un pasabajas con ωc = R2/L. Las dos esquinas en el cruce,
fc = 2.5 kHz, dan C = 1/(2πfcR1) y L = R2/(2πfc). Comprobación: el corte de cada rama con el elemento hallado.

Respuesta del libro: C = 10.61 µF y L = 382 µH.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1 = R2 = 6.0
    omega_c = 2 * math.pi * 2.5e3
    C = 1 / (omega_c * R1)
    L = R2 / omega_c
    return {
        'C [µF]': C * 1e6,
        'L [µH]': L * 1e6,
        'fc del pasaaltas [kHz]': 1 / (2 * math.pi * R1 * C) / 1e3,
        'fc del pasabajas [kHz]': R2 / (2 * math.pi * L) / 1e3,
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
