"""Problema de práctica 9.7 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 384): una ecuación integrodiferencial.

2 dv/dt + 5v + 10∫v dt = 20 cos(5t − 30°). Con d/dt → jω e ∫ → 1/jω, a ω = 5 rad/s:
V (5 + j10 − j2) = 20∠−30°.

Respuesta del libro: v(t) = 2.12 cos(5t − 88°) V.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    omega = 5.0
    coeficiente = 2j * omega + 5 + 10 / (1j * omega)  # 5 + j8
    return {'coeficiente': coeficiente, 'V [V]': fasor(20, -30) / coeficiente}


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
