"""Problema de práctica 12.8 (Alexander y Sadiku, 3.ª ed., sección 12.7, p. 525): dos cargas a 840 V y fp unitario.

Figura 12.22, línea de 840 V a 60 Hz, secuencia abc. Carga 1: estrella de 30 + j40 Ω por fase, S1 = VL²/Z1*.
Carga 2: motor de 48 kW con fp 0.8 en atraso, S2 = 48 + j36 kVA. Para fp unitario, el banco en delta entrega toda la
potencia reactiva, un tercio por capacitor, a la tensión de línea: C = (Q/3)/(ω·VL²). Con fp unitario, IL = P/(√3·VL).

Respuesta del libro: a) 56.47 + j47.29 kVA; b) 15.7 kvar; c) 38.813 A (el cálculo da 15.76 kvar).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    vl, w = 840.0, 2 * math.pi * 60
    s1 = vl**2 / (30 + 40j).conjugate()  # estrella: 3 Vp²/Z* = VL²/Z*
    s2 = complex(48e3, 48e3 * math.tan(math.acos(0.8)))
    s = s1 + s2
    q_capacitor = s.imag / 3
    return {
        'S [kVA]': s / 1e3,
        'fp': s.real / abs(s),
        'Qc por capacitor [kvar]': q_capacitor / 1e3,
        'C por capacitor [µF]': q_capacitor / (w * vl**2) * 1e6,
        'IL con fp unitario [A]': s.real / (math.sqrt(3) * vl),
        'IL sin el banco [A]': abs(s) / (math.sqrt(3) * vl),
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
