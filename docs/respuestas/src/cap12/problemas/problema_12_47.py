"""Problema 12.47 (Alexander y Sadiku, 3.ª ed., sección 12.7): tres cargas en paralelo a 13.8 kV.

Tres cargas en paralelo a 13.8 kV: 250 kVA con fp 0.8 en atraso, 300 kVA con fp 0.95 en adelanto y 450 kVA
con fp 1. Se suman las potencias complejas; IL = |S|/(√3·VL) y fp = P/|S|.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s = 250e3 * fasor(1, math.degrees(math.acos(0.8))) + 300e3 * fasor(1, -math.degrees(math.acos(0.95))) + 450e3
    return {'S [VA]': s, 'IL [A]': abs(s) / (math.sqrt(3) * 13.8e3), 'fp': s.real / abs(s)}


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
