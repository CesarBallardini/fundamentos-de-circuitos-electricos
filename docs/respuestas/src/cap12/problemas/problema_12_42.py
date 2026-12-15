"""Problema 12.42 (Alexander y Sadiku, 3.ª ed., sección 12.7): estrella de 30 − j40 Ω que absorbe 7.2 kW.

Estrella de 30 − j40 Ω por fase que absorbe 7.2 kW. Sólo la parte resistiva absorbe potencia: cada fase
disipa 2.4 kW en 30 Ω, así que IL = √(2400/30); Vp = IL·|Z| = IL·50 Ω y VL = √3·Vp.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    il = math.sqrt(7200 / 3 / 30)
    return {'IL [A]': il, 'VL [V]': math.sqrt(3) * il * abs(30 - 40j)}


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
