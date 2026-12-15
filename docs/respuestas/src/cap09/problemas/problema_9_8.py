"""Problema 9.8 (Alexander y Sadiku, 3.ª ed., sección 9.3): complejos en forma rectangular.

a) 15∠45°/(3 − j4) + j2; b) 8∠−20°/[(2 + j)(3 − j4)] + 10/(−5 + j12); c) 10 + (8∠50°)(5 − j12).
Polar a rectangular con cos y sen; el resultado se escribe como texto con 4 cifras.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def rectangular(z):
    """Texto de un complejo en forma rectangular, con 4 cifras y el signo menos tipográfico: «−0.4243 + j4.97»."""
    signo = '-' if z.imag < 0 else '+'
    return f'{z.real:.4g} {signo} j{abs(z.imag):.4g}'.replace('-', '−')


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    a = fasor(15, 45) / (3 - 4j) + 2j
    b = fasor(8, -20) / ((2 + 1j) * (3 - 4j)) + 10 / (-5 + 12j)
    c = 10 + fasor(8, 50) * (5 - 12j)
    return {'a) z': rectangular(a), 'b) z': rectangular(b), 'c) z': rectangular(c)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
