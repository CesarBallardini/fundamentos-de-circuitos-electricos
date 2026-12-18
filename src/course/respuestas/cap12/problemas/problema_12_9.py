"""Problema 12.9 (Alexander y Sadiku, 3.ª ed., sección 12.3): estrella-estrella de cuatro hilos balanceada.

Estrella-estrella de cuatro hilos de 120 V (abc), carga de 19 + j13 Ω y línea de 1 + j2 Ω por fase.
Ia = Van/(Zl + Z) = 120/(20 + j15); balanceado, la corriente de neutro es cero.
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
    ia, ib, ic = terna(fasor(120, 0) / ((1 + 2j) + (19 + 13j)))
    i_n = ia + ib + ic
    return {'Ia [A]': ia, 'Ib [A]': ib, 'Ic [A]': ic, 'In [A]': 0.0 if abs(i_n) < 1e-9 * abs(ia) else i_n}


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
