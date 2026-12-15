"""Problema 12.24 (Alexander y Sadiku, 3.ª ed., sección 12.5): líneas de 1 + j1 Ω y delta de 60∠30° Ω.

Fuente en delta con Vab = 416∠30° V (abc), líneas de 1 + j1 Ω y delta de 60∠30° Ω por fase. La estrella
equivalente de la fuente tiene Van = Vab/(√3∠30°) = 240.2∠0° V; Ia = Van/(Zl + ZΔ/3) e IAB = Ia∠30°/√3.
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
    van = fasor(416, 30) / fasor(math.sqrt(3), 30)
    ia, ib, ic = terna(van / ((1 + 1j) + fasor(60, 30) / 3))
    iab, ibc, ica = terna(ia * fasor(1 / math.sqrt(3), 30))
    return {'Ia [A]': ia, 'Ib [A]': ib, 'Ic [A]': ic, 'IAB [A]': iab, 'IBC [A]': ibc, 'ICA [A]': ica}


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
