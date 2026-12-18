"""Problema 12.49 (Alexander y Sadiku, 3.ª ed., sección 12.7): ramas de 20 + j10 Ω en delta o en estrella.

Tres ramas de 20 + j10 Ω a 220 V rms de línea, en delta o en estrella. P = 3·V²·R/|Z|², con V = VL en delta
y VL/√3 en estrella: la delta absorbe el triple.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z = 20 + 10j
    return {
        'a) P delta [W]': 3 * 220**2 * z.real / abs(z) ** 2,
        'b) P estrella [W]': 3 * (220 / math.sqrt(3)) ** 2 * z.real / abs(z) ** 2,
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
