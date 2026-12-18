"""Ejemplo 14.8 (Alexander y Sadiku, 3.ª ed., sección 14.6, p. 636): un circuito resonante en paralelo de alta Q.

Figura 14.27: la fuente 10 sen ωt V está aplicada sobre R = 8 kΩ, L = 0.2 mH y C = 8 µF en paralelo.
ω0 = 1/√(LC), Q = R/(ω0L) y B = ω0/Q; con Q tan alto, ω1,2 ≃ ω0 ∓ B/2 (la aproximación que usa el libro). Como la
fuente de tensión está directamente sobre R, la potencia en R es Vm²/2R a cualquier frecuencia.

Respuesta del libro (corregida, véase la errata en los apuntes): ω0 = 25 krad/s, Q = 1600, B = 15.625 rad/s,
ω1 = 24 992 rad/s, ω2 = 25 008 rad/s; P = 6.25 mW en ω0 y también en ω1 y ω2 (el libro da 3.125 mW).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C, Vm = 8e3, 0.2e-3, 8e-6, 10.0
    omega0 = 1 / math.sqrt(L * C)
    Q = R / (omega0 * L)
    B = omega0 / Q
    P = Vm**2 / (2 * R)  # la fuente está sobre R
    return {
        'ω0 [krad/s]': omega0 / 1e3,
        'Q': Q,
        'B [rad/s]': B,
        'ω1 [rad/s]': omega0 - B / 2,
        'ω2 [rad/s]': omega0 + B / 2,
        'P en ω0 [mW]': P * 1e3,
        'P en ω1 y ω2 [mW]': P * 1e3,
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
