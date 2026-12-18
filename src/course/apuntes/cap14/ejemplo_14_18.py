"""Ejemplo 14.18 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 661): el pasabanda de un tono telefónico.

El pasabanda BP2 de la figura 14.65 es un RLC en serie con la salida en R = 600 Ω (figura 14.35); deja pasar de
697 a 852 Hz y está centrado en 770 Hz. B = 2π(f2 − f1), L = R/B (ecuación 14.39) y C = 1/(4π²f0²L).

Respuesta del libro: B = 973.89 rad/s, L = 0.616 H y C = 69.36 nF (el libro calcula C con L redondeada a 0.616 H;
sin redondear, 69.35 nF).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, f1, f2, f0 = 600.0, 697.0, 852.0, 770.0
    B = 2 * math.pi * (f2 - f1)
    L = R / B
    return {'B [rad/s]': B, 'L [H]': L, 'C [nF]': 1 / (4 * math.pi**2 * f0**2 * L) * 1e9}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
