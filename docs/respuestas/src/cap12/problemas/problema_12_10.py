"""Problema 12.10 (Alexander y Sadiku, 3.ª ed., sección 12.3): cuatro hilos con cargas distintas.

Estrella-estrella de cuatro hilos de 220 V (abc) con neutro sin impedancia. Fase a: 2 Ω de línea y 25 − j10 Ω
de carga; fase b: 2 Ω y 20 Ω; fase c: 2 Ω y 10 + j5 Ω. El neutro ideal fija VNn = 0: cada fase es un circuito
aparte y la corriente del neutro, de N a n, es la suma.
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
    va, vb, vc = terna(fasor(220, 0))
    ia, ib, ic = va / (2 + 25 - 10j), vb / (2 + 20), vc / (2 + 10 + 5j)
    return {'Ia [A]': ia, 'Ib [A]': ib, 'Ic [A]': ic, 'In [A]': ia + ib + ic}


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
