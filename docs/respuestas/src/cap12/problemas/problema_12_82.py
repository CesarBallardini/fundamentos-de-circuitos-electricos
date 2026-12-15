"""Problema 12.82 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): estrella y delta a 2400 V.

Línea de 2 + j6 Ω que alimenta una estrella de 400 kVA con fp 0.8 en atraso y una delta de 10 + j8 Ω a
2400 V. La delta absorbe 3·VL²/ZΔ*; por fase, con VAN de las cargas como referencia, Ia = (S/3/VAN)* y
Van = VAN + Ia·Zl.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s = 400e3 * fasor(1, math.degrees(math.acos(0.8))) + 3 * 2400**2 / (10 + 8j).conjugate()
    vcarga = fasor(2400 / math.sqrt(3), 0)
    ia = (s / 3 / vcarga).conjugate()
    return {'VL fuente [V]': math.sqrt(3) * abs(vcarga + ia * (2 + 6j)), 'S cargas [VA]': s}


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
