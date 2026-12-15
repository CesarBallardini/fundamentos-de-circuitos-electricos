"""Problema 13.5 (Alexander y Sadiku, 3.ª ed., sección 13.2): máxima inductancia en serie y en paralelo.

L1 = 25 mH, L2 = 60 mH y k = 0.5. M = k√(L1L2); la mayor inductancia es la de la conexión aditiva: en
serie, L1 + L2 + 2M, y en paralelo, (L1L2 − M²)/(L1 + L2 − 2M).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L1, L2 = 25e-3, 60e-3  # H
    M = 0.5 * math.sqrt(L1 * L2)
    return {
        'M [H]': M,
        'Leq serie [H]': L1 + L2 + 2 * M,
        'Leq paralelo [H]': (L1 * L2 - M**2) / (L1 + L2 - 2 * M),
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
