"""Problema 12.31 (Alexander y Sadiku, 3.ª ed., sección 12.7): delta de 6 kW por fase y su corrección del fp.

Delta balanceada a 240 V de línea, 60 Hz; cada fase toma 6 kW con fp 0.8 en atraso. Sfase = 7.5 kVA∠36.87°;
Zp = VL²/S*; IL = √3·VL/|Zp|; el capacitor en paralelo con cada rama anula los 4.5 kvar de la fase:
C = Q/(ω·VL²).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s_fase = 6000 / 0.8 * fasor(1, math.degrees(math.acos(0.8)))
    zp = 240**2 / s_fase.conjugate()
    return {
        'a) Zp [Ω]': zp,
        'b) IL [A]': math.sqrt(3) * 240 / abs(zp),
        'c) C [F]': s_fase.imag / (2 * math.pi * 60 * 240**2),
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
