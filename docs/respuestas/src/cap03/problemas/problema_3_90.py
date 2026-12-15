"""Problema 3.90 (Alexander y Sadiku, 3.ª ed., sección 3.9): la tensión de entrada que da vo = 4 V.

Figura 3.126: vs y 10 kΩ hasta la base; colector por 1 kΩ a 18 V; emisor por 500 Ω a tierra con vo = 4 V. β = 150,
VBE = 0.7 V. IE = vo/500, IB = IE/(1 + β); LTK de entrada: vs = 10k · IB + VBE + vo.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    beta = 150
    VBE = 0.7  # V
    vo = 4  # V
    IE = vo / 500  # A
    IB = IE / (1 + beta)  # A
    return {
        'vs [V]': 10e3 * IB + VBE + vo,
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
