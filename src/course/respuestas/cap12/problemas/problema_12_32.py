"""Problema 12.32 (Alexander y Sadiku, 3.ª ed., sección 12.7): estrella de 5 kW por fase con fp 0.5.

Estrella balanceada a 60 Hz con Vab = 240∠0° V; cada fase toma 5 kW con fp 0.5 en atraso. Vp = 240/√3;
Sfase = 10 kVA∠60°; ZY = Vp²/S*; Ia = Van/ZY con Van = Vab∠−30°/√3.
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
    van = fasor(240, 0) / fasor(math.sqrt(3), 30)
    z = abs(van) ** 2 / (5000 / 0.5 * fasor(1, 60)).conjugate()
    ia, ib, ic = terna(van / z)
    return {'a) ZY [Ω]': z, 'b) Ia [A]': ia, 'b) Ib [A]': ib, 'b) Ic [A]': ic}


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
