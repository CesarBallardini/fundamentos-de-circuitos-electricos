"""Problema 3.91 (Alexander y Sadiku, 3.ª ed., sección 3.9): polarización con divisor de base.

Figura 3.127: 3 V y 6 kΩ hasta la base, 2 kΩ de la base a tierra; colector por 5 kΩ a 9 V; emisor por 400 Ω a tierra
(vo). β = 200, VBE = 0.7 V. Thevenin de la base (0.75 V, 1.5 kΩ); LTK de entrada con IE = (1 + β)IB; LTK
colector–emisor. La pila de 3 V no tiene polaridad marcada: se toma su borne + arriba, como la de 9 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    beta = 200
    VBE = 0.7  # V
    vth = 3 * 2e3 / (6e3 + 2e3)  # V, Thevenin de la base
    rth = 6e3 * 2e3 / (6e3 + 2e3)  # Ω
    IB = (vth - VBE) / (rth + (1 + beta) * 400)  # A; LTK de entrada
    vo = (1 + beta) * IB * 400  # V
    return {
        'IB [μA]': IB * 1e6,
        'VCE [V]': 9 - 5e3 * beta * IB - vo,
        'vo [V]': vo,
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
