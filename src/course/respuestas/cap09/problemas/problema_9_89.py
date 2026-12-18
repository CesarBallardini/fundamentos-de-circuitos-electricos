"""Problema 9.89 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un inductor que hace resistiva una carga.

A 50 kHz, L en paralelo con la carga 200 Ω + 50 nF; la impedancia neta debe ser resistiva. La susceptancia
−1/(ωL) del inductor cancela la de la carga, B: ωL = 1/B.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 2 * math.pi * 50e3
    B = (1 / (200 + 1 / (1j * omega * 50e-9))).imag  # susceptancia de la carga
    return {'L [mH]': 1 / (omega * B) * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
