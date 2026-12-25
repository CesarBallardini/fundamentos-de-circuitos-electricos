"""Problema de práctica 12.5 (Alexander y Sadiku, 3.ª ed., sección 12.6, p. 519): un Δ-Y balanceado.

Fuente en delta balanceada con Vab = 240∠15° V (secuencia abc, la del ejemplo 12.5 y la de la respuesta del libro) y
carga en estrella de 12 + j15 Ω por fase. La fuente se reemplaza por su estrella equivalente, Van = Vab/(√3∠30°), y
por fase Ia = Van/ZY; Ib = Ia∠−120°, Ic = Ia∠120°.

Respuesta del libro: 7.21∠−66.34°, 7.21∠−173.66°, 7.21∠53.66° A (errata: la segunda es 7.21∠173.66° A).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    a = fasor(1, 120)
    vab = fasor(240, 15)
    van = vab / (1 - a**2)  # Vab = Van − Vbn = Van(1 − a²)
    ia = van / (12 + 15j)
    return {'Van [V]': van, 'Ia [A]': ia, 'Ib [A]': ia * a**2, 'Ic [A]': ia * a}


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
