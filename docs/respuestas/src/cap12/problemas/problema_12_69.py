"""Problema 12.69 (Alexander y Sadiku, 3.ª ed., sección 12.10): tres cargas balanceadas a 208 V y su línea.

Tres cargas balanceadas: 16 kVA con fp 0.85 en atraso, 12 kVA con fp 0.6 en atraso y 8 kW con fp 1, a 208 V
de línea. Se suman las potencias complejas; IL = |S|/(√3·208). La línea de 0.4 − j0.8 Ω agrega 3·IL²·Zl a lo que
entrega la fuente.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s = 16e3 * fasor(1, math.degrees(math.acos(0.85))) + 12e3 * fasor(1, math.degrees(math.acos(0.6))) + 8e3
    il = abs(s) / (math.sqrt(3) * 208)
    return {'IL [A]': il, 'S cargas [VA]': s, 'S fuente [VA]': s + 3 * il**2 * (0.4 - 0.8j)}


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
