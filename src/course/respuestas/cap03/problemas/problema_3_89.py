"""Problema 3.89 (Alexander y Sadiku, 3.ª ed., sección 3.9): polarización de un transistor.

Figura 3.125: 3 V y una pila de 0.7 V en serie (se suman) con 100 kΩ hasta la base; emisor a tierra; el colector
cierra por una pila de 15 V (+ del lado del colector) y 1 kΩ. β = 100, VBE = 0.7 V. LTK base–emisor:
IB = (3 + 0.7 − VBE)/100k; LTK colector–emisor: VCE = 15 − 1k · βIB.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    beta = 100
    VBE = 0.7  # V
    IB = (3 + 0.7 - VBE) / 100e3  # A; LTK base–emisor
    VCE = 15 - 1e3 * beta * IB  # V; LTK colector–emisor
    return {
        'IB [μA]': IB * 1e6,
        'VCE [V]': VCE,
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
