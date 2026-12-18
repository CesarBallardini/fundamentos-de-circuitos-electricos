"""Problema 11.66 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia de la carga de un inversor.

Inversor ideal: 4∠45° V (eficaz) a la entrada − por 4 + j3 kΩ, realimentación de 2 + j4 kΩ, y la carga
6 − j2 kΩ a la salida. Vo = −Vs(2 + j4)/(4 + j3); I = Vo/(6 − j2) kΩ; P = Irms²·6 kΩ.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(4, math.radians(45))  # V rms
    Zi, Zf = (4 + 3j) * 1e3, (2 + 4j) * 1e3  # Ω
    Vo = -Vs * Zf / Zi
    I_carga = Vo / ((6 - 2j) * 1e3)
    return {'P 6 kΩ [W]': abs(I_carga) ** 2 * 6e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
