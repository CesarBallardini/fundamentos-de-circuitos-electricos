"""Problema 11.37 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de una suma de tres corrientes.

i = 8 + 4 sen(t + 10°) + 6 cos(2t + 30°) A: tres frecuencias distintas (0, 1 y 2 rad/s), cuyos aportes se
suman en cuadratura: Irms² = 8² + 4²/2 + 6²/2 = 90.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Irms [A]': math.sqrt(8**2 + 4**2 / 2 + 6**2 / 2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
