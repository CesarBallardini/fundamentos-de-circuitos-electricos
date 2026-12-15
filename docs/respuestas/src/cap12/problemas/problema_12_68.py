"""Problema 12.68 (Alexander y Sadiku, 3.ª ed., sección 12.10): alternador en estrella de 330 V y 8.4 A.

Alternador en estrella con 330 V de línea, 8.4 A de línea y 4.5 kW. |S| = √3·VL·IL; fp = P/|S|; en
estrella la corriente de fase es la de línea y Vp = VL/√3.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s = math.sqrt(3) * 330 * 8.4
    return {'a) |S| [VA]': s, 'b) fp': 4500 / s, 'c) Ip [A]': 8.4, 'd) Vp [V]': 330 / math.sqrt(3)}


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
