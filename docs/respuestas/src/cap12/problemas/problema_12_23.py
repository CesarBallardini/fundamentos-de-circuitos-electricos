"""Problema 12.23 (Alexander y Sadiku, 3.ª ed., sección 12.5): delta de 25∠60° Ω medida con dos wattímetros.

Sistema de 202 V rms de línea (abc, VAB a 0°) con una delta de 25∠60° Ω. IL = √3·202/25. Los wattímetros
van en las líneas A y C con la línea B como común: W1 = Re(VAB·Ia*) y W2 = Re(VCB·Ic*); su suma es la potencia
total. Con θ = 60°, W1 = VL·IL·cos(θ + 30°) = 0 (un residuo de redondeo se imprime 0).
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
    vab, vbc, vca = terna(fasor(202, 0))
    iab, ibc, ica = (v / fasor(25, 60) for v in (vab, vbc, vca))
    ia, ic = iab - ica, ica - ibc
    w1, w2 = (vab * ia.conjugate()).real, (-vbc * ic.conjugate()).real
    return {
        'a) IL [A]': abs(ia),
        'b) W1 (línea A) [W]': 0.0 if abs(w1) < 1e-9 * max(1.0, abs(w2)) else w1,
        'b) W2 (línea C) [W]': w2,
        'b) P [W]': w1 + w2,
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
