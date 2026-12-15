"""Problema 12.71 (Alexander y Sadiku, 3.ª ed., sección 12.10): delta desbalanceada medida con dos wattímetros.

Delta desbalanceada (AB 20 Ω, BC 10 − j10 Ω, CA 12 + j5 Ω) con Vab = 208∠0° V (abc) y dos wattímetros:
W1 en la línea a y W2 en la c, con sus bobinas de tensión a la línea b. W1 = Re(Vab·Ia*), W2 = Re(Vcb·Ic*); la
potencia aparente total es |Σ Vlínea·Ifase*|.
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
    vab, vbc, vca = terna(fasor(208, 0))
    iab, ibc, ica = vab / 20, vbc / (10 - 10j), vca / (12 + 5j)
    ia, ic = iab - ica, ica - ibc
    s = vab * iab.conjugate() + vbc * ibc.conjugate() + vca * ica.conjugate()
    return {
        'a) W1 [W]': (vab * ia.conjugate()).real,
        'a) W2 [W]': (-vbc * ic.conjugate()).real,
        'b) |S| [VA]': abs(s),
        'S [VA]': s,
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
