"""Problema de práctica 12.14 (Alexander y Sadiku, 3.ª ed., sección 12.10, p. 539): la carga a partir de dos lecturas.

Figura 12.35, carga balanceada en estrella, VL = 208 V, P1 = −560 W y P2 = 800 W. PT = P1 + P2,
QT = √3(P2 − P1), θ = atan(QT/PT), fp = cos θ; IL = ST/(√3·VL) y, en la estrella, Zp = (VL/√3)/IL con el ángulo θ.
Comprobación: las lecturas recalculadas con la impedancia, P1 = VL·IL·cos(θ + 30°) y P2 = VL·IL·cos(θ − 30°).

Respuesta del libro: a) 240 W; b) 2355.6 var; c) 0.1014; d) 18.25∠84.18° Ω, inductiva (el cálculo da 18.27 Ω).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    p1, p2, vl = -560.0, 800.0, 208.0
    pt = p1 + p2
    qt = math.sqrt(3) * (p2 - p1)
    theta = math.atan2(qt, pt)
    il = math.hypot(pt, qt) / (math.sqrt(3) * vl)
    zp = fasor(vl / math.sqrt(3) / il, math.degrees(theta))
    return {
        'PT [W]': pt,
        'QT [var]': qt,
        'fp': math.cos(theta),
        'Zp [Ω]': zp,
        'P1 con la impedancia hallada [W]': vl * il * math.cos(theta + math.radians(30)),
        'P2 con la impedancia hallada [W]': vl * il * math.cos(theta - math.radians(30)),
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
