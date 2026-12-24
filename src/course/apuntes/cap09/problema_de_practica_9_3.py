"""Problema de práctica 9.3 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 382): operaciones con complejos.

a) [(5 + j2)(−1 + j4) − 5∠60°]*; b) (10 + j5 + 3∠40°)/(−3 + j4) + 10∠30°.

Respuesta del libro: a) −15.5 − j13.67; b) 8.293 + j2.2.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    a = ((5 + 2j) * (-1 + 4j) - fasor(5, 60)).conjugate()
    b = (10 + 5j + fasor(3, 40)) / (-3 + 4j) + fasor(10, 30)
    return {'a) z': a, 'b) z': b}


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
