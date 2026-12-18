"""Problema 14.26 (Alexander y Sadiku, 3.ª ed., sección 14.5): ω0, Q y B de una bobina con pérdidas y un capacitor.

Una bobina de 3 Ω y 100 mH en serie con un capacitor de 50 pF y una resistencia de 6 Ω, alimentados con 110 V
eficaces: un RLC en serie con R = 3 + 6 = 9 Ω. ω0 = 1/√(LC), Q = ω0L/R y B = R/L (la tensión de la fuente no
interviene).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 3.0 + 6.0, 0.1, 50e-12
    omega0 = 1 / math.sqrt(L * C)
    return {'ω0 [rad/s]': omega0, 'Q': omega0 * L / R, 'B [rad/s]': R / L}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
