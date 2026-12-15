"""Problema 7.82 (Alexander y Sadiku, 3.ª ed., sección 7.9): resistencia para una constante de tiempo dada.

Un capacitor de 100 µF debe dar una constante de tiempo de 3 ms: R = τ/C. Es un problema de diseño: no lleva
netlist.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'R [Ω]': 3e-3 / 100e-6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
