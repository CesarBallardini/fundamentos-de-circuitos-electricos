"""Problema 12.1 (Alexander y Sadiku, 3.ª ed., sección 12.2): tensiones de fase de un generador en estrella.

Generador en estrella con tensión de línea Vab = 400∠0° V (referencia). En secuencia abc, Vab = √3·Van∠30°;
en acb, Vab = √3·Van∠−30°. Las otras dos tensiones de fase se obtienen girando ∓120° según la secuencia.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def terna(va, secuencia='abc'):
    """Las tres tensiones (o corrientes) balanceadas que empiezan en va: (Va, Vb, Vc)."""
    giro = -120.0 if secuencia == 'abc' else 120.0
    return va, va * fasor(1, giro), va * fasor(1, -giro)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vab = fasor(400, 0)
    a = terna(vab / fasor(math.sqrt(3), 30), 'abc')
    b = terna(vab / fasor(math.sqrt(3), -30), 'acb')
    return {
        'a) Van [V]': a[0],
        'a) Vbn [V]': a[1],
        'a) Vcn [V]': a[2],
        'b) Van [V]': b[0],
        'b) Vbn [V]': b[1],
        'b) Vcn [V]': b[2],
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
