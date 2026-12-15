"""Problema 12.67 (Alexander y Sadiku, 3.ª ed., sección 12.10): motor y focos en una red de cuatro hilos.

Cuatro hilos a 120 V de fase (abc): un motor balanceado de 260 kVA con fp 0.85 en atraso y focos de 24, 15 y
9 kW en las fases a, b y c. Cada wattímetro (bobina de tensión a neutro) lee el tercio de la potencia activa del
motor más los focos de su fase; por el neutro sólo vuelve la suma de las corrientes de los focos, (P/Vfase)*,
porque las del motor suman cero.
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
    p_motor = 260e3 * 0.85 / 3
    focos = (24e3, 15e3, 9e3)
    v = terna(fasor(120, 0))
    return {
        'a) Wa [W]': p_motor + focos[0],
        'a) Wb [W]': p_motor + focos[1],
        'a) Wc [W]': p_motor + focos[2],
        'b) In [A]': sum((p / vf).conjugate() for p, vf in zip(focos, v, strict=True)),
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
