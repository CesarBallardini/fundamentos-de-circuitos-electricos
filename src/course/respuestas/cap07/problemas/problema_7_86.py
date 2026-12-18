"""Problema 7.86 (Alexander y Sadiku, 3.ª ed., sección 7.9): duración del pulso de una soldadora.

12 V cargan 2 µF a través de una resistencia variable entre 100 kΩ y 1 MΩ; el pulso dura lo que tarda el
capacitor en ir de 0 a 8 V. v = 12(1 − e^(−t/RC)) = 8 V da t = RC·ln 3, en los dos extremos de R.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    factor = math.log(12.0 / (12.0 - 8.0))
    return {'t mínimo [s]': 100e3 * 2e-6 * factor, 't máximo [s]': 1e6 * 2e-6 * factor}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
