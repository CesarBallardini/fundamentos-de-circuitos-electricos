"""Problema 9.15 (Alexander y Sadiku, 3.ª ed., sección 9.3): determinantes de matrices complejas.

a) [[10 + j6, 2 − j3], [−5, −1 + j]]; b) [[20∠−30°, −4∠−10°], [16∠0°, 3∠45°]];
c) [[1 − j, −j, 0], [j, 1, −j], [1, j, 1 + j]]. Se calculan con numpy.linalg.det (ad − bc en los 2×2).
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
    A = np.array([[10 + 6j, 2 - 3j], [-5, -1 + 1j]])
    B = np.array([[fasor(20, -30), -fasor(4, -10)], [fasor(16, 0), fasor(3, 45)]])
    C = np.array([[1 - 1j, -1j, 0], [1j, 1, -1j], [1, 1j, 1 + 1j]])
    return {'a) z': complex(np.linalg.det(A)), 'b) z': complex(np.linalg.det(B)), 'c) z': complex(np.linalg.det(C))}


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
