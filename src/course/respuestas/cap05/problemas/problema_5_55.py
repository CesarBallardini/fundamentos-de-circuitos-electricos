"""Problema 5.55 (Alexander y Sadiku, 3.ª ed., sección 5.8): tres etapas con 42 dB en total.

Tres etapas en cascada con 42 dB de ganancia total; las dos primeras tienen la misma ganancia A y la tercera,
un cuarto de ella. A·A·(A/4) = 10^(42/20), así que A = (4·10^(42/20))^(1/3).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    A = (4 * 10 ** (42 / 20)) ** (1 / 3)  # A·A·(A/4) = 10^(42/20)
    return {'A1 = A2': A, 'A3': A / 4, 'A1 = A2 [dB]': math.log10(A) * 20, 'A3 [dB]': math.log10(A / 4) * 20}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
