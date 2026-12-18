"""Problema 12.22 (Alexander y Sadiku, 3.ª ed., sección 12.5): una delta y una estrella en paralelo.

Fuente en delta de 208 V (abc, Vab a 0°), líneas de 2 Ω y, en paralelo, una delta de 12 − j15 Ω y una
estrella ZY. El enunciado no da ZY: se toma ZY = 4 + j6 Ω (edición en inglés). La fuente pasa a estrella
(Van = 208∠−30°/√3) y la delta a estrella (4 − j5 Ω), en paralelo con ZY; Ia = Van/(Zl + ZΔ/3 ∥ ZY).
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


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z_y = 4 + 6j  # dato supuesto: el enunciado no lo da
    van = fasor(208, 0) / fasor(math.sqrt(3), 30)
    ia, ib, ic = terna(van / (2 + par((12 - 15j) / 3, z_y)))
    return {'Ia [A]': ia, 'Ib [A]': ib, 'Ic [A]': ic}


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
