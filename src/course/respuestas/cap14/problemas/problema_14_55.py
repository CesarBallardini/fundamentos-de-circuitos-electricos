"""Problema 14.55 (Alexander y Sadiku, 3.ª ed., sección 14.7): media potencia de un pasabanda RLC en serie.

Pasabanda RLC en serie con R = 10 Ω, L = 25 mH y C = 0.4 µF: ω0 = 1/√(LC), B = R/L,
ω1,2 = ∓B/2 + √(ω0² + (B/2)²) y Q = ω0/B.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 10.0, 25e-3, 0.4e-6
    omega0 = 1 / math.sqrt(L * C)
    B = R / L
    raiz = math.sqrt(omega0**2 + (B / 2) ** 2)
    omega1, omega2 = raiz - B / 2, raiz + B / 2
    return {
        'ω1 [rad/s]': omega1,
        'ω2 [rad/s]': omega2,
        'f1 [Hz]': omega1 / (2 * math.pi),
        'f2 [Hz]': omega2 / (2 * math.pi),
        'Q': omega0 / B,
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
