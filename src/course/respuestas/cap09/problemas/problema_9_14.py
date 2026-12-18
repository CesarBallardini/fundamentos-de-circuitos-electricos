"""Problema 9.14 (Alexander y Sadiku, 3.ª ed., sección 9.3): tres expresiones con complejos.

a) [(5 − j6) − (2 + j8)]/[(−3 + j4)(5 − j) + (4 − j6)];
b) (240∠75° + 160∠−30°)(60 − j80)/[(67 + j84)(20∠32°)]; c) [(10 + j20)/(3 + j4)]²·√[(10 + j5)(16 − j20)], con la
raíz principal (ángulo en (−90°, 90°]).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) z': ((5 - 6j) - (2 + 8j)) / ((-3 + 4j) * (5 - 1j) + (4 - 6j)),
        'b) z': (fasor(240, 75) + fasor(160, -30)) * (60 - 80j) / ((67 + 84j) * fasor(20, 32)),
        'c) z': ((10 + 20j) / (3 + 4j)) ** 2 * cmath.sqrt((10 + 5j) * (16 - 20j)),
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
