"""Problema 12.61 (Alexander y Sadiku, 3.ª ed., sección 12.9): capacitores en delta y estrella de 10 + j15 Ω.

Estrella de 240 V (abc), líneas de 4 + j3 Ω, una delta de capacitores de −j36 Ω y una estrella de
10 + j15 Ω. Balanceado: la delta pasa a −j12 Ω por fase, en paralelo con 10 + j15 Ω; Ia = Van/(Zl + Zp) y VBN es
la tensión de fase de la carga en la fase b, Ia·Zp girada −120°.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    zp = par(-36j / 3, 10 + 15j)
    ia = fasor(240, 0) / ((4 + 3j) + zp)
    return {'IaA [A]': ia, 'VBN [V]': ia * zp * fasor(1, -120)}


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
