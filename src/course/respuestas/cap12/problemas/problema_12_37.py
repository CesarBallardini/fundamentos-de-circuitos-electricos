"""Problema 12.37 (Alexander y Sadiku, 3.ª ed., sección 12.7): estrella de 12 kW con fp 0.6 en adelanto.

Carga en estrella balanceada de 12 kW con fp 0.6 en adelanto a 208 V de línea. |S| = 12/0.6 = 20 kVA;
IL = |S|/(√3·208); ZL = (Vp/IL)∠−53.13° (ángulo negativo: carga capacitiva).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    il = 12e3 / 0.6 / (math.sqrt(3) * 208)
    return {'IL [A]': il, 'ZL [Ω]': fasor(208 / math.sqrt(3) / il, -math.degrees(math.acos(0.6)))}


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
