"""Problema 12.50 (Alexander y Sadiku, 3.ª ed., sección 12.7): la segunda de dos estrellas en paralelo.

Dos estrellas en paralelo toman 8 kVA con fp 0.6 en atraso a 240 V rms; una toma 3 kW con fp 1.
S2 = S − S1 = 1.8 + j6.4 kVA; por fase, Z2 = Vp²/(S2/3)*.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s2 = 8e3 * fasor(1, math.degrees(math.acos(0.6))) - 3e3
    return {'S2 [VA]': s2, 'Z2 [Ω]': (240 / math.sqrt(3)) ** 2 / (s2 / 3).conjugate()}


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
