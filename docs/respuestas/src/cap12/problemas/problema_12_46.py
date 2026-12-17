"""Problema 12.46 (Alexander y Sadiku, 3.ª ed., sección 12.7): tres resistencias de 100 Ω en estrella o en delta.

Tres resistencias de 100 Ω a 110 V de línea, en estrella o en delta. En estrella cada una recibe VL/√3 y en delta
VL: P = 3·V²/R.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    p_y = 3 * (110 / math.sqrt(3)) ** 2 / 100
    p_d = 3 * 110**2 / 100
    mayor = 'delta (3 veces la de la estrella)' if p_d > p_y else 'estrella'
    return {'P estrella [W]': p_y, 'P delta [W]': p_d, 'mayor': mayor}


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
