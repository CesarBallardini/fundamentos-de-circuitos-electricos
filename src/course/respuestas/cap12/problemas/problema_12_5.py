"""Problema 12.5 (Alexander y Sadiku, 3.ª ed., sección 12.2): tensiones de línea de una carga en estrella.

Tensiones línea-neutro de 150 V de pico a 32°, −88° y 152° (secuencia abc). Con fasores de pico,
VAB = VAN − VBN = 150√3∠62°, y las otras dos por diferencia; cada una se escribe como función del tiempo.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def coseno(amplitud, fase):
    """Texto KaTeX de amplitud·cos(ωt + fase), con la fase llevada a [−180°, 180°)."""
    fase = (fase + 180.0) % 360.0 - 180.0
    signo = '-' if fase < 0 else '+'
    argumento = r'\omega t' if abs(fase) < 1e-9 else rf'\omega t {signo} {abs(fase):.4g}^\circ'
    return f'${amplitud:.4g}\\cos({argumento})$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    van, vbn, vcn = fasor(150, 32), fasor(150, -88), fasor(150, 152)
    vab, vbc, vca = van - vbn, vbn - vcn, vcn - van
    return {
        'vAB(t) [V]': coseno(abs(vab), math.degrees(cmath.phase(vab))),
        'vBC(t) [V]': coseno(abs(vbc), math.degrees(cmath.phase(vbc))),
        'vCA(t) [V]': coseno(abs(vca), math.degrees(cmath.phase(vca))),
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
