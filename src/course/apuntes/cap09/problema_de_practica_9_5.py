"""Problema de práctica 9.5 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 383): del fasor a la senoide.

a) V = −10∠30° V = 10∠210° V (= 10∠−150° V): v = 10 cos(ωt + 210°) V.
b) I = j(5 − j12) A = 12 + j5 A = 13∠22.62° A: i = 13 cos(ωt + 22.62°) A.

Respuesta del libro: a) v(t) = 10 cos(ωt + 210°) V; b) i(t) = 13 cos(ωt + 22.62°) A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    return {'a) V [V]': -fasor(10, 30), 'b) I [A]': 1j * (5 - 12j)}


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
