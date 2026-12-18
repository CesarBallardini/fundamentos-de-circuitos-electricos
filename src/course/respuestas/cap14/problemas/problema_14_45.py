"""Problema 14.45 (Alexander y Sadiku, 3.ª ed., sección 14.6): RLC en paralelo alimentado a través de 30 kΩ.

La fuente Vs con 30 kΩ en serie alimenta, en paralelo, 50 µF, 10 mH y 50 kΩ. Vista desde la bobina, la fuente
con los dos resistores es un Thevenin con R = 30 kΩ ∥ 50 kΩ: un RLC en paralelo con esa R. ω0 = 1/√(LC),
B = 1/RC y Q = ω0RC.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 30e3 * 50e3 / (30e3 + 50e3)
    L, C = 10e-3, 50e-6
    omega0 = 1 / math.sqrt(L * C)
    return {'ω0 [rad/s]': omega0, 'B [rad/s]': 1 / (R * C), 'Q': omega0 * R * C}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
