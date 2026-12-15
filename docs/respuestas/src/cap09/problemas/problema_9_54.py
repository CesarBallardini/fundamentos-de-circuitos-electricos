"""Problema 9.54 (Alexander y Sadiku, 3.ª ed., sección 9.5): la fuente que da una corriente de carga dada.

a–0 2 Ω; a–b −j2 Ω; b–0 j4 Ω; Vs entre b (+) y c; c–0 j2 Ω; c–d −j1 Ω; d–0 1 Ω con Io = 2∠0° A. Desde la
carga hacia la fuente: Vc = Io(1 − j1), LCK en c, y la corriente de la fuente vuelve a b por (2 − j2) ∥ j4.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Io = 2.0
    Vc = Io * (1 - 1j)
    I_fuente = Vc / 2j + Io  # sale de b, atraviesa la fuente y llega a c
    Vb = -I_fuente / (1 / (2 - 2j) + 1 / 4j)
    return {'Vs [V]': Vb - Vc}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
