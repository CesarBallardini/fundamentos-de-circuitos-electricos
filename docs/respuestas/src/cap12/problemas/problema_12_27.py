"""Problema 12.27 (Alexander y Sadiku, 3.ª ed., sección 12.6): tensión de línea en una estrella desde una delta.

Fuente en delta con Vab = 208∠0° V rms, línea de 2 + j1 Ω y estrella de 6 + j4 Ω por fase.
Van = 120.1∠−30° V; Ia = Van/(8 + j5); VAN = Ia(6 + j4), y la tensión de línea de la carga es
VAB = √3·VAN∠30°.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    van = fasor(208, 0) / fasor(math.sqrt(3), 30)
    v_carga = van / ((2 + 1j) + (6 + 4j)) * (6 + 4j)  # VAN, por divisor de tensión
    return {'VL carga [V]': math.sqrt(3) * abs(v_carga), 'VAB [V]': v_carga * fasor(math.sqrt(3), 30)}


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
