"""Problema 12.74 (Alexander y Sadiku, 3.ª ed., sección 12.10): dos fuentes contra una línea común y una estrella.

Dos fuentes de 208 V (0° y −60°) contra una línea común alimentan una estrella de 60 − j30 Ω sin neutro: las
líneas exteriores están a Vt = 208∠0° y Vb = 208∠−60° V respecto de la común. El centro de la estrella queda en
(Vt + 0 + Vb)/3 (Millman con ramas iguales); W = Re(V·I*) de cada línea exterior.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def millman(tensiones, impedancias):
    """Tensión VNn del neutro de una estrella sin neutro: Σ(V/Z)/Σ(1/Z), con V las fuentes respecto de n."""
    return sum(v / z for v, z in zip(tensiones, impedancias, strict=True)) / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z = 60 - 30j
    vt, vb = fasor(208, 0), fasor(208, -60)
    vs = millman((vt, 0, vb), (z, z, z))
    it, ib = (vt - vs) / z, (vb - vs) / z
    w1, w2 = (vt * it.conjugate()).real, (vb * ib.conjugate()).real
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
