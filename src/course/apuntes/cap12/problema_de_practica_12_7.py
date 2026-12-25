"""Problema de práctica 12.7 (Alexander y Sadiku, 3.ª ed., sección 12.7, p. 523): la corriente de línea de un motor.

Motor trifásico de 30 kW con fp 0.85 en atraso y 440 V de línea. P = √3·VL·IL·fp da IL = P/(√3·VL·fp).
Comprobación: S = P/fp = √3·VL·IL.

Respuesta del libro: 46.31 A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    p, fp, vl = 30e3, 0.85, 440.0
    il = p / (math.sqrt(3) * vl * fp)
    return {'IL [A]': il, 'S [kVA]': p / fp / 1e3, 'Q [kvar]': p / fp * math.sin(math.acos(fp)) / 1e3}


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
