"""Problema 14.33 (Alexander y Sadiku, 3.ª ed., sección 14.6): frecuencias de media potencia con Q = 120.

Un resonante en paralelo con Q = 120 y ω0 = 6 × 10⁶ rad/s: B = ω0/Q, y las frecuencias de media potencia son
ω1,2 = ∓B/2 + √(ω0² + (B/2)²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega0, Q = 6e6, 120.0
    B = omega0 / Q
    raiz = math.sqrt(omega0**2 + (B / 2) ** 2)
    return {'B [rad/s]': B, 'ω1 [rad/s]': raiz - B / 2, 'ω2 [rad/s]': raiz + B / 2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
