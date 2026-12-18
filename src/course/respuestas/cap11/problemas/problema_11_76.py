"""Problema 11.76 (Alexander y Sadiku, 3.ª ed., sección 11.9): lectura de un wattímetro entre dos fuentes.

La fuente 12∠0° V alimenta, por 4 Ω y −j3 Ω, el nodo b, con j2 Ω y 8 Ω a tierra; la bobina de corriente va
de b a c y la de tensión mide Vb; en c, una fuente de 3∠30° A entra desde tierra, así que por la bobina circula
Ibc = −3∠30° A. Nodal en b; el wattímetro lee Re(Vb Ibc*), negativo porque la fuente de corriente entrega
potencia hacia b. Fasores eficaces.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is = cmath.rect(3, math.radians(30))  # A rms
    Z1 = 4 - 3j  # 4 Ω y −j3 Ω
    Ibc = -Is  # la única salida de c es la fuente
    Vb = (12 / Z1 - Ibc) / (1 / Z1 + 1 / 2j + 1 / 8)  # nodal en b
    return {'P wattímetro [W]': (Vb * Ibc.conjugate()).real}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
