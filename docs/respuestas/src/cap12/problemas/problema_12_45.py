"""Problema 12.45 (Alexander y Sadiku, 3.ª ed., sección 12.7): tensión en el generador de una carga de 450 kW.

Estrella de 450 kW, fp 0.708 en atraso, a 440 V de línea, con línea de 0.5 + j2 Ω. IL = P/(√3·VL·fp),
atrasada acos 0.708 respecto de VAN (referencia); Van = VAN + Ia(0.5 + j2); VL = √3·|Van|.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vcarga = fasor(440 / math.sqrt(3), 0)
    il = 450e3 / (math.sqrt(3) * 440 * 0.708)
    vs = vcarga + fasor(il, -math.degrees(math.acos(0.708))) * (0.5 + 2j)
    return {'IL [A]': il, 'VL generador [V]': math.sqrt(3) * abs(vs)}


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
