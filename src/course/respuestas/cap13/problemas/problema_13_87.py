"""Problema 13.87 (Alexander y Sadiku, 3.ª ed., sección 13.9): acoplamiento de una antena a un receptor.

Antena de 75 Ω y receptor de 300 Ω. Con la antena en el primario y el receptor en el secundario:
300/n² = 75 Ω, n = N2/N1 = 2 (1:2); expresada como N1/N2, la relación es 0.5.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = math.sqrt(300 / 75)
    return {'n': n, 'con n = N1/N2: n': 1 / n}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
