"""Ejemplo 12.14 (Alexander y Sadiku, 3.ª ed., sección 12.10, pp. 538–539): potencias e impedancia con dos wattímetros.

Dos wattímetros leen P1 = 1560 W y P2 = 2100 W en una carga en delta balanceada con 220 V de línea.
PT = P1 + P2 y QT = √3(P2 − P1); tan θ = QT/PT; en la delta Vp = VL, así que Ip = (PT/3)/(VL·cos θ) y
Zp = (VL/Ip)∠θ.

Respuesta del libro: PT = 3660 W, Pp = 1220 W; QT = 935.3 var, Qp = 311.77 var; θ = 14.33°, fp = 0.9689 en atraso; Ip =
5.723 A; Zp = 38.44∠14.33° Ω.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    p1, p2, vl = 1560.0, 2100.0, 220.0
    pt = p1 + p2
    qt = math.sqrt(3) * (p2 - p1)
    theta = math.degrees(math.atan(qt / pt))
    fp = math.cos(math.radians(theta))
    ip = pt / 3 / (vl * fp)  # en la delta, la tensión de fase es la de línea
    return {
        'PT [W]': pt,
        'Pp [W]': pt / 3,
        'QT [var]': qt,
        'Qp [var]': qt / 3,
        'θ [°]': theta,
        'fp': fp,
        'Ip [A]': ip,
        'Zp [Ω]': fasor(vl / ip, theta),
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
