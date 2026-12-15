"""Problema 11.4 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia de los resistores y de la fuente.

Fasores de pico. La fuente 20∠30° V alimenta, por un resistor de 5 Ω, el nodo b, del que bajan j4 Ω y la rama
8 − j6 Ω. Nodal en b: (Vb − Vs)/5 + Vb/(j4) + Vb/(8 − j6) = 0. P = ½|I|²R en cada resistor; la fuente entrega la
suma (conservación).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(20, math.radians(30))  # V, pico
    Z8 = 8 - 6j  # Ω
    Vb = (Vs / 5) / (1 / 5 + 1 / 4j + 1 / Z8)  # nodal en b
    I5 = (Vs - Vb) / 5
    I8 = Vb / Z8
    return {
        'P 5 Ω [W]': 0.5 * abs(I5) ** 2 * 5,
        'P 8 Ω [W]': 0.5 * abs(I8) ** 2 * 8,
        'P fuente, entregada [W]': 0.5 * (Vs * I5.conjugate()).real,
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
