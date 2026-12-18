"""Problema 12.59 (Alexander y Sadiku, 3.ª ed., sección 12.9): estrella de 0.2 mF, 40 Ω y 10 mH a 60 Hz.

Estrella de 100 V (abc) a 60 Hz con carga en estrella sin neutro: A, un capacitor de 0.2 mF; B, 40 Ω;
C, una bobina de 10 mH (la figura rotula 10 mF y dibuja una bobina: se toma 10 mH). Millman da VNn; VAN = Van −
VNn, etc.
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


def millman(tensiones, impedancias):
    """Tensión VNn del neutro de una estrella sin neutro: Σ(V/Z)/Σ(1/Z), con V las fuentes respecto de n."""
    return sum(v / z for v, z in zip(tensiones, impedancias, strict=True)) / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w = 2 * math.pi * 60
    z = (1 / (1j * w * 0.2e-3), 40.0, 1j * w * 10e-3)
    v = terna(fasor(100, 0))
    vnn = millman(v, z)
    van, vbn, vcn = (vf - vnn for vf in v)
    return {'VAN [V]': van, 'VBN [V]': vbn, 'VCN [V]': vcn}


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
