"""Problema 12.83 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): motor de 120 hp y calefactor de 80 kW.

Motor de 120 hp con rendimiento del 95 % y fp 0.707 en atraso, en paralelo con un calefactor de 80 kW, a
480 V. El motor toma 120·746/0.95 W y Q = P·tan(acos 0.707); IL = |S|/(√3·480).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    p_motor = 120 * 746 / 0.95
    s = p_motor * (1 + 1j * math.tan(math.acos(0.707))) + 80e3
    return {'S [VA]': s, 'IL [A]': abs(s) / (math.sqrt(3) * 480)}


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
