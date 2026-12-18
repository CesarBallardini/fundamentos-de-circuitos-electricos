"""Problema 12.66 (Alexander y Sadiku, 3.ª ed., sección 12.10): estrella resistiva con tres wattímetros.

Red de cuatro hilos de 208 V de línea (abc, V1n a 0°) con una estrella resistiva de 48, 40 y 60 Ω y tres
wattímetros con la bobina de tensión al neutro. Con neutro ideal cada resistencia recibe Vp = 208/√3; cada
wattímetro lee Re(V·I*) = Vp²/R de su fase; In, en el sentido de su flecha (hacia la carga), es −(I1 + I2 + I3).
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
    vp = 208 / math.sqrt(3)
    v = terna(fasor(vp, 0))
    i1, i2, i3 = (vf / r for vf, r in zip(v, (48.0, 40.0, 60.0), strict=True))
    w = [(vf * i.conjugate()).real for vf, i in zip(v, (i1, i2, i3), strict=True)]
    return {
        'a) Vp [V]': vp,
        'b) I1 [A]': i1,
        'b) I2 [A]': i2,
        'b) I3 [A]': i3,
        'b) In [A]': -(i1 + i2 + i3),
        'c) W1 [W]': w[0],
        'c) W2 [W]': w[1],
        'c) W3 [W]': w[2],
        'd) P [W]': sum(w),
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
