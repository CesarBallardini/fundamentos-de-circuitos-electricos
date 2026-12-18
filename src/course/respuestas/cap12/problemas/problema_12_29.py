"""Problema 12.29 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia compleja de una delta de 51 + j45 Ω.

Estrella-delta balanceado: Van = 120∠0° V rms, delta de 51 + j45 Ω y línea de 0.4 + j1.2 Ω. ZΔ/3 = 17 + j15 Ω;
Ia = 120/(17.4 + j16.2); la carga absorbe S = 3·|Ia|²·ZΔ/3 (sin la potencia de la línea).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z_y = (51 + 45j) / 3
    ia = fasor(120, 0) / ((0.4 + 1.2j) + z_y)
    return {'S carga [VA]': 3 * abs(ia) ** 2 * z_y}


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
