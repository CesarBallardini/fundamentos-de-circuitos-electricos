"""Ejemplo 9.4 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 382): fasores de dos senoides.

a) i = 6 cos(50t − 40°) A ya está en la forma Am cos(ωt + φ): I = 6∠−40° A. b) v = −4 sen(30t + 50°) V:
−sen x = cos(x + 90°), así que V = 4∠140° V.

Respuesta del libro: a) I = 6∠−40° A; b) V = 4∠140° V.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    I_fasor = fasor(6, -40)
    V = fasor(4, 50 + 90)  # −4 sen(30t + 50°) = 4 cos(30t + 140°)
    return {'a) I [A]': I_fasor, 'b) V [V]': V}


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
