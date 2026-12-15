"""Problema 12.70 (Alexander y Sadiku, 3.ª ed., sección 12.10): motor medido con dos wattímetros.

Motor en estrella a 240 V de línea y 6 A, medido con dos wattímetros que leen P1 = 1200 W (el enunciado dice
1200 Ω) y P2 = −400 W. P = P1 + P2, Q = √3(P2 − P1), tan θ = Q/P; |Zp| = Vp/IL con el ángulo θ.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    p1, p2 = 1200.0, -400.0
    theta = math.degrees(math.atan(math.sqrt(3) * (p2 - p1) / (p1 + p2)))
    return {
        'P [W]': p1 + p2,
        'Q [var]': math.sqrt(3) * (p2 - p1),
        'fp': math.cos(math.radians(theta)),
        'Zp [Ω]': fasor(240 / math.sqrt(3) / 6, theta),
    }


def main():
    """Imprime cada magnitud, «nombre = valor unidad»; un fasor, además, con su módulo y su ángulo."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω, ∠ y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: se imprime 0.
            real, imag = (x if abs(x) > 1e-9 * abs(valor) else 0.0 for x in (valor.real, valor.imag))
            modulo = f'{abs(valor):.6g} {unidad}'.rstrip()
            print(f'{nombre} = {real:.6g}{imag:+.6g}j {unidad}'.rstrip())
            print(f'{" " * len(nombre)} = {modulo} ∠ {math.degrees(math.atan2(imag, real)):.6g}°')
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
