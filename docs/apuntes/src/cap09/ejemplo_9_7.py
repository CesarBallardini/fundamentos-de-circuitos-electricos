"""Ejemplo 9.7 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 384): una ecuación integrodiferencial con fasores.

4i + 8∫i dt − 3 di/dt = 50 cos(2t + 75°). Con ω = 2, la derivada es multiplicar por jω y la integral
dividir por jω: I(4 + 8/(j2) − 3·j2) = I(4 − j10) = 50∠75°. Es la respuesta de estado estable.

Respuesta del libro: i = 4.642 cos(2t + 143.2°) A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    omega = 2.0
    I_fasor = fasor(50, 75) / (4 + 8 / (1j * omega) - 3 * 1j * omega)
    return {'I [A]': I_fasor, 'Im [A]': abs(I_fasor), 'φ [°]': math.degrees(cmath.phase(I_fasor))}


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
