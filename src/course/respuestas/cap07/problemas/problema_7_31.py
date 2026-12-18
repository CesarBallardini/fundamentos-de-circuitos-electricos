"""Problema 7.31 (Alexander y Sadiku, 3.ª ed., sección 7.4): integrales con impulsos en t = 2 y en t = 0.

a) La integral de e^(−4t²)δ(t − 2) vale e^(−16); b) la de [5δ(t) + e^(−t)δ(t) + cos(2πt)δ(t)] vale
5 + e^0 + cos 0. Propiedad de selección del impulso.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'a)': math.exp(-4.0 * 2.0**2), 'b)': 5.0 + math.exp(-0.0) + math.cos(0.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
