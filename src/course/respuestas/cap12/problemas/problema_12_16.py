"""Problema 12.16 (Alexander y Sadiku, 3.ª ed., sección 12.4): corrientes de línea de una delta con IAC dada.

Delta balanceada (abc) con IAC = 10∠−30° A. ICA = −IAC; en abc, IAB = ICA∠−120°, IBC = IAB∠−120°; las
corrientes de línea, por la LCK: Ia = IAB − ICA, Ib = IBC − IAB, Ic = ICA − IBC. Con VAB = 110∠0° V,
Z = VAB/IAB.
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
    ica = -fasor(10, -30)
    iab, ibc, _ = terna(ica * fasor(1, -120))
    return {
        'a) Ia [A]': iab - ica,
        'a) Ib [A]': ibc - iab,
        'a) Ic [A]': ica - ibc,
        'b) Z [Ω]': fasor(110, 0) / iab,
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
