"""Problema 13.3 (Alexander y Sadiku, 3.ª ed., sección 13.2): inductancias a partir de las conexiones en serie.

Dos bobinas acopladas dan 250 mH en serie aditiva y 150 mH en serie opuesta, y L1 = 3L2. Como
L1 + L2 ± 2M valen 250 y 150 mH, la diferencia da 4M = 100 mH y la suma L1 + L2 = 200 mH; con L1 = 3L2 se obtiene cada
una, y k = M/√(L1L2).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    aditiva, opuesta = 0.25, 0.15  # H
    M = (aditiva - opuesta) / 4
    L2 = (aditiva + opuesta) / 2 / 4  # L1 + L2 = 4 L2
    L1 = 3 * L2
    return {'L1 [H]': L1, 'L2 [H]': L2, 'M [H]': M, 'k': M / math.sqrt(L1 * L2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
