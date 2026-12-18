"""Problema 8.81 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): C y L de un RLC paralelo subamortiguado.

RLC paralelo subamortiguado con R = 200 Ω, frecuencia de oscilación fd = 4 kHz y envolvente con τ = 0.25 s.
α = 1/τ = 1/(2RC) da C; ω0² = ωd² + α² = 1/(LC) da L.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 200.0  # Ω
    alfa, omega_d = 1 / 0.25, 2 * math.pi * 4e3  # Np/s, rad/s
    C = 1 / (2 * R * alfa)  # F
    L = 1 / ((omega_d**2 + alfa**2) * C)  # H
    return {'C [µF]': C * 1e6, 'L [µH]': L * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
