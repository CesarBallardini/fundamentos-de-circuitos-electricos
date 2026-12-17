"""Problema 12.56 (Alexander y Sadiku, 3.ª ed., sección 12.8): estrella de 440 V con una delta de j10, 20 y −j5 Ω.

Estrella de 440 V (abc) unida sin línea a una delta: AB j10 Ω, BC 20 Ω, CA −j5 Ω. Las tensiones de línea
quedan aplicadas a cada rama: IAB = Vab/ZAB, etc.; Ia = IAB − ICA; P se obtiene del resistor y la fuente entrega
Σ Vfase·I*.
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
    vf = terna(fasor(440, 0))
    vab, vbc, vca = terna(vf[0] * fasor(math.sqrt(3), 30))
    iab, ibc, ica = vab / 10j, vbc / 20, vca / -5j
    il = (iab - ica, ibc - iab, ica - ibc)
    return {
        'a) Ia [A]': il[0],
        'a) Ib [A]': il[1],
        'a) Ic [A]': il[2],
        'b) P [W]': abs(ibc) ** 2 * 20,
        'c) S fuente [VA]': sum(v * i.conjugate() for v, i in zip(vf, il, strict=True)),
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
