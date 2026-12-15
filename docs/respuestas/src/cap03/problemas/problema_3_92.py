"""Problema 3.92 (Alexander y Sadiku, 3.ª ed., sección 3.9): polarización por realimentación de colector.

Figura 3.128: 12 V y 5 kΩ hasta el colector (VC); 10 kΩ del colector a la base; emisor por 4 kΩ a tierra. β = 100,
VBE = 0.7 V. LTK 12 V → 5 kΩ → 10 kΩ → base–emisor → 4 kΩ, con (1 + β)IB en el 5 kΩ (IC + IB) y en el 4 kΩ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    beta = 100
    VBE = 0.7  # V
    IB = (12 - VBE) / (5e3 * (1 + beta) + 10e3 + 4e3 * (1 + beta))  # A
    return {
        'IB [μA]': IB * 1e6,
        'VC [V]': 12 - 5e3 * (1 + beta) * IB,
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
