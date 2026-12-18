"""Problema 12.44 (Alexander y Sadiku, 3.ª ed., sección 12.7): tensión y fp en la fuente de una delta de 12 + j5 kVA.

Línea de 1 + j3 Ω que alimenta una delta de 12 + j5 kVA con 240 V de línea en la carga. Por fase,
VAN = 138.6∠0° V, Ia = (S/3/VAN)*, Van = VAN + Ia(1 + j3); VL = √3·|Van|; el fp de la fuente es P/|S| de lo que
entrega, 3·Van·Ia*.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vcarga = fasor(240 / math.sqrt(3), 0)
    ia = ((12e3 + 5e3j) / 3 / vcarga).conjugate()
    vs = vcarga + ia * (1 + 3j)
    s_fuente = 3 * vs * ia.conjugate()
    return {'VL fuente [V]': math.sqrt(3) * abs(vs), 'fp fuente': s_fuente.real / abs(s_fuente)}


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
