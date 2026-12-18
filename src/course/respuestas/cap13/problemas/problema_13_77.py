"""Problema 13.77 (Alexander y Sadiku, 3.ª ed., sección 13.7): transformador de poste para un foco.

Transformador de poste entre un conductor de 13.2 kV de línea y tierra, con 120 V en el secundario, que
alimenta un foco de 100 W. El primario ve la tensión de fase, 13.2 kV/√3: n = 120/7621 e I = (100/120)·n. La
figura rotula 13.2 kV sobre el primario: con esa lectura, n = 120/13 200.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = 120 / (13.2e3 / math.sqrt(3))
    n_rotulo = 120 / 13.2e3
    return {
        'n': n,
        'I línea [A]': 100 / 120 * n,
        'con 13.2 kV en el primario: n': n_rotulo,
        'con 13.2 kV en el primario: I línea [A]': 100 / 120 * n_rotulo,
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
