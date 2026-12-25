"""Problema de práctica 12.4 (Alexander y Sadiku, 3.ª ed., sección 12.5, p. 516): de la corriente de línea a la delta.

Fuente y carga en delta, secuencia abc, ZΔ = 18 + j12 Ω, Ia = 22.5∠35° A. En la delta, Ia = √3·IAB∠−30°, así que
IAB = Ia/(√3∠−30°); sin impedancia de línea, VAB = IAB·ZΔ es también la tensión de la fuente Vab. Comprobación:
Ia = IAB − ICA con ICA = IAB∠120°.

Respuesta del libro: IAB = 13∠65° A, VAB = 281.5∠98.69° V (errata: 281.0∠98.69° V, porque 12.99 A · 21.63 Ω = 281.0 V).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    a = fasor(1, 120)
    ia = fasor(22.5, 35)
    zd = 18 + 12j
    iab = ia / (1 - a)  # Ia = IAB − ICA = IAB(1 − a)
    return {'IAB [A]': iab, 'VAB [V]': iab * zd, 'Ia [A]': iab - iab * a}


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
