"""Problema 12.57 (Alexander y Sadiku, 3.ª ed., sección 12.8): estrella desbalanceada sin neutro a 110 V.

Estrella de 110 V (abc) con carga en estrella desbalanceada sin neutro: 80 + j50, 20 + j30 y 60 − j40 Ω.
Millman: VNn = Σ(V/Z)/Σ(1/Z); Ia = (Va − VNn)/ZA, etc.; las tres corrientes suman cero.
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
    v = terna(fasor(110, 0))
    z = (80 + 50j, 20 + 30j, 60 - 40j)
    vnn = millman(v, z)
    ia, ib, ic = ((vf - vnn) / zf for vf, zf in zip(v, z, strict=True))
    return {'Ia [A]': ia, 'Ib [A]': ib, 'Ic [A]': ic, 'VNn [V]': vnn}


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
