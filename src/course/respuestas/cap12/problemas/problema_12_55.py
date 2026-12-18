"""Problema 12.55 (Alexander y Sadiku, 3.ª ed., sección 12.8): delta desbalanceada a 240 V de línea.

Delta desbalanceada (AB j25 Ω, BC 30∠30° Ω, CA 40 Ω) a 240 V rms de línea en secuencia abc, con
VAB = 240∠0° V de referencia. IAB = VAB/ZAB, IBC = VBC/ZBC, ICA = VCA/ZCA; S = Σ V·I*.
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
    vab, vbc, vca = terna(fasor(240, 0))
    i = (vab / 25j, vbc / fasor(30, 30), vca / 40)
    return {
        'IAB [A]': i[0],
        'IBC [A]': i[1],
        'ICA [A]': i[2],
        'S [VA]': sum(v * x.conjugate() for v, x in zip((vab, vbc, vca), i, strict=True)),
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
