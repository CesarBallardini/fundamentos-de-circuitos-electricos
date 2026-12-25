"""Problema de práctica 12.3 (Alexander y Sadiku, 3.ª ed., sección 12.4, p. 514): delta con la tensión de línea dada.

Fuente en estrella, secuencia abc, VAB = 180∠−20° V; carga en delta de 20∠40° Ω por rama, sin impedancia de línea.
Corrientes de fase IAB = VAB/ZΔ, IBC = IAB∠−120°, ICA = IAB∠120°; de línea, Ia = IAB − ICA = √3·IAB∠−30°.
Comprobación por fase: Van = VAB/(√3∠30°) y Ia = Van/(ZΔ/3).

Respuesta del libro: 9∠−60°, 9∠−180°, 9∠60° A (de fase); 15.59∠−90°, 15.59∠−150°, 15.59∠30° A (de línea; errata:
la segunda es 15.59∠150° A).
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
    vab = fasor(180, -20)
    zd = fasor(20, 40)
    iab = vab / zd
    ia = iab - iab * a  # IAB − ICA
    van = vab / (1 - a**2)
    return {
        'IAB [A]': iab,
        'IBC [A]': iab * a**2,
        'ICA [A]': iab * a,
        'Ia [A]': ia,
        'Ib [A]': ia * a**2,
        'Ic [A]': ia * a,
        'Ia por fase [A]': van / (zd / 3),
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
