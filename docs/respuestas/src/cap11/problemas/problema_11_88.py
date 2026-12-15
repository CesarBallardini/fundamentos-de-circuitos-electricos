"""Problema 11.88 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia y potencia aparente.

110 V rms y 2 A rms desfasados 55°: P = Vrms Irms cos θ y |S| = Vrms Irms.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'a) P [W]': 110 * 2 * math.cos(math.radians(55)), 'b) |S| [VA]': 110 * 2.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
