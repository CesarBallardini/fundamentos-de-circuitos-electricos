"""Ejemplo 12.15 (Alexander y Sadiku, 3.ª ed., sección 12.10, p. 540): dos wattímetros en una estrella balanceada.

Figura 12.35: carga en estrella de 8 + j6 Ω por fase con 208 V de línea; W1 en la línea a con la bobina de
tensión en Vab y W2 en la línea c con Vcb. IL = (208/√3)/|ZY|; P1 = VL·IL·cos(θ + 30°), P2 = VL·IL·cos(θ − 30°);
PT = P1 + P2 y QT = √3(P2 − P1).

Respuesta del libro: IL = 12 A; P1 = 980.48 W, P2 = 2478.1 W; PT = 3.459 kW, QT = 2.594 kvar (el libro redondea IL a 12
A).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    z_y = 8 + 6j
    vl = 208.0
    il = vl / math.sqrt(3) / abs(z_y)
    theta = math.degrees(cmath.phase(z_y))
    p1 = vl * il * math.cos(math.radians(theta + 30))
    p2 = vl * il * math.cos(math.radians(theta - 30))
    return {'IL [A]': il, 'P1 [W]': p1, 'P2 [W]': p2, 'PT [W]': p1 + p2, 'QT [var]': math.sqrt(3) * (p2 - p1)}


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
