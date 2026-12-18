"""Problema 11.56 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia compleja que entrega una fuente de corriente.

La fuente de 2∠30° A (eficaz) entra al nodo a, con 5 Ω a tierra; de a, 3 + j4 Ω lleva al nodo b, con −j2 Ω
y 6 Ω a tierra. La impedancia que ve la fuente es Z = 5 ∥ [3 + j4 + (−j2 ∥ 6)]; S = Va Is* = |Is|²Z.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is = cmath.rect(2, math.radians(30))  # A rms
    Zb = -2j * 6 / (6 - 2j)  # −j2 Ω ∥ 6 Ω
    Zr = 3 + 4j + Zb
    Z = 5 * Zr / (5 + Zr)
    Va = Is * Z
    return {'S entregada [VA]': Va * Is.conjugate()}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
