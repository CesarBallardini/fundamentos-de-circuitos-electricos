"""Problema 14.7 (Alexander y Sadiku, 3.ª ed., sección 14.3): módulo a partir de la ganancia en decibeles.

Para tensiones, HdB = 20·log10|H|, así que |H| = 10^(HdB/20). Las ganancias son 0.05 dB, −6.2 dB y 104.7 dB.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ganancias_db = {'a': 0.05, 'b': -6.2, 'c': 104.7}
    return {f'{parte}) |H|': 10 ** (g / 20) for parte, g in ganancias_db.items()}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
