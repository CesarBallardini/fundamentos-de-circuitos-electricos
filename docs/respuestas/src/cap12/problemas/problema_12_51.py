"""Problema 12.51 (Alexander y Sadiku, 3.ª ed., sección 12.8): delta desbalanceada unida a una fuente en delta.

Fuente en delta de 240 V unida sin línea a una delta con Z1 (AB) = 8 + j6, Z2 (BC) = 4.2 − j2.2 y
Z3 (CA) = 10 Ω. Por las polaridades de la figura, Vab = 240∠0°, Vbc = 240∠120° y Vca = 240∠−120° V (secuencia
acb). Cada rama de la carga está en paralelo con una fuente: IAB = Vab/Z1, etc.; LCK en los vértices.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vab, vbc, vca = fasor(240, 0), fasor(240, 120), fasor(240, -120)
    iab, ibc, ica = vab / (8 + 6j), vbc / (4.2 - 2.2j), vca / 10
    return {
        'a) IAB [A]': iab,
        'a) IBC [A]': ibc,
        'a) ICA [A]': ica,
        'b) IaA [A]': iab - ica,
        'b) IbB [A]': ibc - iab,
        'b) IcC [A]': ica - ibc,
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
