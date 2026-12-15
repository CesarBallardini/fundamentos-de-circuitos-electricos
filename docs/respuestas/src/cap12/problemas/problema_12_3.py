"""Problema 12.3 (Alexander y Sadiku, 3.ª ed., sección 12.2): secuencia de una terna y la tensión Van.

Terna balanceada con Vbn = 208∠130° V y Vcn = 208∠10° V. Vcn atrasa 120° a Vbn, como en la secuencia abc;
entonces Van adelanta 120° a Vbn.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vbn, vcn = fasor(208, 130), fasor(208, 10)
    secuencia = 'abc' if abs(math.degrees(cmath.phase(vcn / vbn)) + 120.0) < 1e-6 else 'acb'
    van = vbn * fasor(1, 120 if secuencia == 'abc' else -120)
    return {'secuencia': secuencia, 'Van [V]': van}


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
