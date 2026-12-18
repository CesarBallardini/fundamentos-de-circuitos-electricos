"""Problema 12.43 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia de las dos cargas del problema 12.15.

Circuito del problema 12.15: 210 V de línea, líneas de 1 + j1 Ω, una delta de 24 − j30 Ω y una estrella de
12 + j5 Ω. Con Ia del equivalente por fase, las dos cargas juntas absorben S = 3·|Ia|²·(ZΔ/3 ∥ ZY), sin la
potencia de las líneas.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    zc = par((24 - 30j) / 3, 12 + 5j)
    ia = fasor(210 / math.sqrt(3), 0) / ((1 + 1j) + zc)
    return {'S cargas [VA]': 3 * abs(ia) ** 2 * zc}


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
