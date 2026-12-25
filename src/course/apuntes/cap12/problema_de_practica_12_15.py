"""Problema de práctica 12.15 (Alexander y Sadiku, 3.ª ed., sección 12.10, p. 540): lecturas con una delta.

La carga de la figura 12.35 conectada en delta, con Zp = 30 − j40 Ω por rama y VL = 440 V, secuencia abc. En la
delta, Ip = VL/|Zp| e IL = √3·Ip; con θ = −53.13°, P1 = VL·IL·cos(θ + 30°), P2 = VL·IL·cos(θ − 30°),
PT = P1 + P2 y QT = √3(P2 − P1). Comprobación: QT = 3·Ip²·X con X = −40 Ω.

Respuesta del libro: 6.166 kW, 0.8021 kW, 6.968 kW, −9.291 kvar (con IL redondeada a 15.24 A).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    vl, zp = 440.0, 30 - 40j
    ip = vl / abs(zp)
    il = math.sqrt(3) * ip
    theta = cmath.phase(zp)
    p1 = vl * il * math.cos(theta + math.radians(30))
    p2 = vl * il * math.cos(theta - math.radians(30))
    return {
        'P1 [W]': p1,
        'P2 [W]': p2,
        'PT [W]': p1 + p2,
        'QT [var]': math.sqrt(3) * (p2 - p1),
        'QT por la impedancia [var]': 3 * ip**2 * zp.imag,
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
