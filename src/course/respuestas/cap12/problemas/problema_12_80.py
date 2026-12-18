"""Problema 12.80 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): la carga desconocida de tres.

Tres cargas: 6 kVA con fp 0.83 en atraso, una desconocida y 8 kW con fp 0.7071 en adelanto; en total toman
84.6 A a 208 V con fp 0.8 en atraso. Stotal = √3·208·84.6∠36.87°; la carga desconocida es Stotal − S1 − S3.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s_total = math.sqrt(3) * 208 * 84.6 * fasor(1, math.degrees(math.acos(0.8)))
    s1 = 6e3 * fasor(1, math.degrees(math.acos(0.83)))
    s3 = 8e3 / 0.7071 * fasor(1, -math.degrees(math.acos(0.7071)))
    s2 = s_total - s1 - s3
    return {'S2 [VA]': s2, '|S2| [VA]': abs(s2), 'fp2': s2.real / abs(s2)}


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
