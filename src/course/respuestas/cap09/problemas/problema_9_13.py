"""Problema 9.13 (Alexander y Sadiku, 3.ª ed., sección 9.3): tres evaluaciones con complejos.

a) (2 + j3)/(1 − j6) + (7 − j8)/(−5 + j11); b) (5∠10°)(10∠−40°)/[(4∠−80°)(−6∠50°)], donde −6∠50° es
6∠−130°; c) el determinante 2×2 de [[2 + j3, −j2], [−j2, 8 − j5]].
"""

import cmath
import math
import sys

import numpy as np


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    D = np.array([[2 + 3j, -2j], [-2j, 8 - 5j]])
    return {
        'a) z': (2 + 3j) / (1 - 6j) + (7 - 8j) / (-5 + 11j),
        'b) z': fasor(5, 10) * fasor(10, -40) / (fasor(4, -80) * fasor(-6, 50)),
        'c) z': complex(np.linalg.det(D)),
    }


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
