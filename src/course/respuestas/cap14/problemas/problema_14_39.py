"""Problema 14.39 (Alexander y Sadiku, 3.ª ed., sección 14.6): resonancia de un circuito tanque.

Una fuente de corriente Io cos ωt alimenta, en paralelo, la rama de 40 mH en serie con 50 Ω y un capacitor de
1 µF. Y = jωC + 1/(R + jωL) es real cuando ωC(R² + ω²L²) = ωL, es decir ω0² = 1/(LC) − R²/L²; allí
Y = R/(R² + ω0²L²) y Z(ω0) = (R² + (ω0L)²)/R.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 50.0, 40e-3, 1e-6
    omega0 = math.sqrt(1 / (L * C) - (R / L) ** 2)
    return {'ω0 [rad/s]': omega0, 'f0 [Hz]': omega0 / (2 * math.pi), 'Z(ω0) [Ω]': (R**2 + (omega0 * L) ** 2) / R}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
