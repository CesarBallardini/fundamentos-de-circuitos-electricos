"""Problema de práctica 12.13 (Alexander y Sadiku, 3.ª ed., sección 12.10, p. 538): tres wattímetros en la delta.

La delta de la figura 12.24 (problema de práctica 12.9) con los tres wattímetros de la figura 12.33 y el punto común
o en la línea B: cada wattímetro lee Re(Vko·Ik*), con Vao = Vab, Vbo = 0 y Vco = Vcb. Sin neutro, la suma es la
potencia total aunque o esté sobre una línea. Comprobación: la potencia de las resistencias de la delta.

Respuesta del libro: a) 2722 W, 0 W, 6177 W; b) 8899 W.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def corrientes():
    """Tensiones de línea y corrientes de fase y de línea de la delta de la figura 12.24 (Vab de referencia)."""
    a = fasor(1, 120)
    vab = fasor(200, 0)
    vbc, vca = vab * a**2, vab * a
    iab, ibc, ica = vab / (10 - 5j), vbc / 16, vca / (8 + 6j)
    return (vab, vbc, vca), (iab, ibc, ica), (iab - ica, ibc - iab, ica - ibc)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    (vab, vbc, _), ip, il = corrientes()
    p1 = (vab * il[0].conjugate()).real
    p2 = 0.0  # la bobina de tensión del segundo queda entre B y B
    p3 = (-vbc * il[2].conjugate()).real  # Vcb = −Vbc
    resistencias = abs(ip[0]) ** 2 * 10 + abs(ip[1]) ** 2 * 16 + abs(ip[2]) ** 2 * 8
    return {'P1 [W]': p1, 'P2 [W]': p2, 'P3 [W]': p3, 'PT [W]': p1 + p2 + p3, 'PT por resistores [W]': resistencias}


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
