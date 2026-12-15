"""Problema 9.91 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un capacitor que anula la reactancia.

C en serie con 300 Ω ∥ 20 µH; a 10 MHz la impedancia neta debe ser resistiva: la reactancia −1/(ωC) del
capacitor cancela la parte imaginaria X del paralelo.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 2 * math.pi * 10e6
    X = (1 / (1 / 300 + 1 / (1j * omega * 20e-6))).imag  # parte imaginaria de 300 Ω ∥ 20 µH
    return {'C [pF]': 1 / (omega * X) * 1e12}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
