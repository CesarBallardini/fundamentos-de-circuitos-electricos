"""Problema 14.29 (Alexander y Sadiku, 3.ª ed., sección 14.5): RLC en paralelo visto a través de un Thevenin.

La fuente vs con 12 kΩ en serie alimenta, en paralelo, 45 kΩ, 1 µF y 60 mH. Vista desde el capacitor, la fuente
con los dos resistores es un Thevenin con R = 12 kΩ ∥ 45 kΩ: un RLC en paralelo con esa R. ω0 = 1/√(LC),
Q = ω0RC y B = 1/RC (la pulsación de la fuente no interviene).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 12e3 * 45e3 / (12e3 + 45e3)
    L, C = 60e-3, 1e-6
    omega0 = 1 / math.sqrt(L * C)
    return {'R equivalente [Ω]': R, 'ω0 [rad/s]': omega0, 'Q': omega0 * R * C, 'B [rad/s]': 1 / (R * C)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
