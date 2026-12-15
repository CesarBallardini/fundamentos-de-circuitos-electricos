"""Problema 12.72 (Alexander y Sadiku, 3.ª ed., sección 12.10): la delta del problema 12.11 con dos wattímetros.

La delta de 2 − j3 Ω del problema 12.11 (Van = 120∠0° V, abc) medida con dos wattímetros: W1 con la bobina
de corriente en la línea a y la de tensión entre a y b; W2, en la línea c y entre c y b. W1 = Re(Vab·Ia*) y
W2 = Re(Vcb·Ic*).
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
    vab, vbc, vca = terna(fasor(120, 0) * fasor(math.sqrt(3), 30))
    iab, ibc, ica = (v / (2 - 3j) for v in (vab, vbc, vca))
    w1 = (vab * (iab - ica).conjugate()).real
    w2 = (-vbc * (ica - ibc).conjugate()).real
    return {'W1 [W]': w1, 'W2 [W]': w2, 'P [W]': w1 + w2}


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
