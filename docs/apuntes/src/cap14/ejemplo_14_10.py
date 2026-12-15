"""Ejemplo 14.10 (Alexander y Sadiku, 3.ª ed., sección 14.7, pp. 640–641): un pasabajas pasivo de segundo orden.

Figura 14.39: la bobina L va en serie y la salida es la tensión de R y C en paralelo. Con R ∥ 1/sC = R/(1 + sRC),
el divisor da H(s) = R/(s²RLC + sL + R): H(0) = 1 y H(∞) = 0, un pasabajas. Con R = 2 kΩ, L = 2 H y C = 2 µF,
el corte es donde |H|² = 1/2: (1 − ω²LC)² + (ωL/R)² = 2, una bicuadrada en x = ω²,
(LC)²x² + ((L/R)² − 2LC)x − 1 = 0, de la que sirve la raíz positiva.

Respuesta del libro: pasabajas, H(0) = 1, H(∞) = 0 y ωc = 742 rad/s.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C = 2e3, 2.0, 2e-6
    num, den = [R], [R * L * C, L, R]  # H(s) = R/(s²RLC + sL + R)
    a, b = (L * C) ** 2, (L / R) ** 2 - 2 * L * C
    x = (-b + math.sqrt(b * b + 4 * a)) / (2 * a)  # la raíz positiva de ax² + bx − 1 = 0
    return {
        'H(0)': num[-1] / den[-1],
        'H(∞)': 0.0 if len(num) < len(den) else num[0] / den[0],
        'ωc [rad/s]': math.sqrt(x),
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
