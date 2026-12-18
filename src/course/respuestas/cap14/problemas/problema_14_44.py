"""Problema 14.44 (Alexander y Sadiku, 3.ª ed., sección 14.6): resistencia de entrada en la resonancia.

Entre los bornes, en paralelo: 1 Ω, 20 mH y la rama de 9 µF en serie con 0.1 Ω. Como en el problema 14.38, la
parte imaginaria de Y se anula en ω0 = 1/√(LC − R²C²), con R = 0.1 Ω (el resistor de 1 Ω sólo suma a la parte
real). Allí Zen = 1/Y es real.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, L, C, R2 = 1.0, 20e-3, 9e-6, 0.1
    omega0 = 1 / math.sqrt(L * C - R2**2 * C**2)
    s = 1j * omega0
    Y = 1 / R1 + 1 / (s * L) + 1 / (R2 + 1 / (s * C))
    return {'ω0 [rad/s]': omega0, 'Zen(ω0) [Ω]': (1 / Y).real}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
