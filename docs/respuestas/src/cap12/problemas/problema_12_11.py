"""Problema 12.11 (Alexander y Sadiku, 3.ª ed., sección 12.4): estrella de 120 V con una delta de 2 − j3 Ω.

Fuente en estrella abc con Van = 120∠0° V y carga en delta de 2 − j3 Ω por fase, sin impedancia de línea.
Vab = √3·120∠30°; la corriente de fase IAB = Vab/Zp y la de línea, Ia = √3·IAB∠−30°.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vab = fasor(120, 0) * fasor(math.sqrt(3), 30)
    iab = vab / (2 - 3j)
    ia = iab - iab * fasor(1, 120)  # Ia = IAB − ICA
    return {'VL [V]': abs(vab), 'IL [A]': abs(ia), 'Vab [V]': vab, 'IAB [A]': iab, 'Ia [A]': ia}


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
