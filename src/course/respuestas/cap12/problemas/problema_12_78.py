"""Problema 12.78 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): capacitores para llevar el fp a 0.95.

Carga inductiva en estrella de 51 kW y 60 kVA a 440 V, 60 Hz. Q = √(60² − 51²) kvar; la nueva Q es
P·tan(acos 0.95); cada capacitor aporta un tercio de la diferencia a la tensión de fase Vp = 440/√3:
C = Qc/(ω·Vp²).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    q1 = math.sqrt(60e3**2 - 51e3**2)
    q2 = 51e3 * math.tan(math.acos(0.95))
    qc = (q1 - q2) / 3
    return {'Qc por fase [var]': qc, 'C [F]': qc / (2 * math.pi * 60 * (440 / math.sqrt(3)) ** 2)}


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
