"""Problema de práctica 9.6 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 384): la suma de dos tensiones.

v1 = −10 sen(ωt + 30°) V = 10 cos(ωt + 120°) V y v2 = 20 cos(ωt − 45°) V: V = V1 + V2.

Respuesta del libro: v(t) = 10.66 cos(ωt − 30.95°) V.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    V1 = -fasor(10, 30 - 90)  # −10 sen(ωt + 30°) = 10 cos(ωt + 120°)
    V2 = fasor(20, -45)
    return {'V1 [V]': V1, 'V2 [V]': V2, 'V [V]': V1 + V2}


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
