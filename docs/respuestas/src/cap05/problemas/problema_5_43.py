"""Problema 5.43 (Alexander y Sadiku, 3.ª ed., sección 5.6): un sumador de cuatro entradas como promediador.

Un sumador de cuatro entradas de 12 kΩ promedia si Rf/R = 1/4: Rf = 12 kΩ/4.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, entradas = 12e3, 4
    return {'Rf [kΩ]': (R / entradas) * 1e-3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
