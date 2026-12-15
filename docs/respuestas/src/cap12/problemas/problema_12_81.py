"""Problema 12.81 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): cuatro cargas a 480 V.

Cuatro cargas balanceadas (150 kVA con fp 0.8 en adelanto, 100 kW, 200 kVA con fp 0.6 en atraso y
80 kW + 95 kvar) a 480 V, con una línea de 0.02 + j0.05 Ω por fase. Stotal; por fase, con VAN de las cargas como
referencia, Ia = (S/3/VAN)* y Van = VAN + Ia·Zl.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s = (
        150e3 * fasor(1, -math.degrees(math.acos(0.8)))
        + 100e3
        + 200e3 * fasor(1, math.degrees(math.acos(0.6)))
        + (80e3 + 95e3j)
    )
    vcarga = fasor(480 / math.sqrt(3), 0)
    ia = (s / 3 / vcarga).conjugate()
    return {'S cargas [VA]': s, 'VL fuente [V]': math.sqrt(3) * abs(vcarga + ia * (0.02 + 0.05j))}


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
