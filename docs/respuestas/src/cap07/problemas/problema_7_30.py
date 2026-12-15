"""Problema 7.30 (Alexander y Sadiku, 3.ª ed., sección 7.4): integrales con un impulso desplazado.

a) La integral de 4t²δ(t − 1) vale 4t² en t = 1; b) la de 4t²cos(2πt)δ(t − 0.5) vale 4t²cos(2πt) en t = 0.5.
Es la propiedad de selección: el impulso se queda con el valor del resto del integrando en su instante.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'a)': 4.0 * 1.0**2, 'b)': 4.0 * 0.5**2 * math.cos(2.0 * math.pi * 0.5)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
