"""Problema 12.40 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia de una delta de 21 + j24 Ω.

Estrella de 100 V rms (abc), líneas de 1 + j0.5 Ω y delta de 21 + j24 Ω. ZΔ/3 = 7 + j8 Ω;
Ia = 100/(8 + j8.5); P = 3·|Ia|²·7 Ω.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z_y = (21 + 24j) / 3
    ia = 100 / ((1 + 0.5j) + z_y)
    return {'P [W]': 3 * abs(ia) ** 2 * z_y.real}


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
