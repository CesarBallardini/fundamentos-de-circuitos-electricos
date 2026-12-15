"""Problema 12.13 (Alexander y Sadiku, 3.ª ed., sección 12.4): corriente de línea y potencia de una delta de 9 − j6 Ω.

Fuente en estrella de 110 V rms (abc), línea de 2 Ω y delta de 9 − j6 Ω por fase. ZΔ/3 = 3 − j2 Ω; por fase,
la impedancia total es 5 − j2 Ω e Ia = 110/(5 − j2); la carga absorbe P = 3·|Ia|²·Re(ZΔ/3).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z_y = (9 - 6j) / 3
    ia = fasor(110, 0) / (2 + z_y)
    return {'IL [A]': abs(ia), 'Ia [A]': ia, 'P [W]': 3 * abs(ia) ** 2 * z_y.real}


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
