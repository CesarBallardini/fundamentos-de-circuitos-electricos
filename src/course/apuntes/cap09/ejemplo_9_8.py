"""Ejemplo 9.8 (Alexander y Sadiku, 3.ª ed., sección 9.4, p. 386): corriente de un inductor.

Una tensión v = 12 cos(60t + 45°) V sobre un inductor de 0.1 H. Con ω = 60 rad/s, jωL = j6 Ω e
I = V/(jωL): la corriente se atrasa 90° de la tensión.

Respuesta del libro: i = 2 cos(60t − 45°) A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    omega, L = 60.0, 0.1
    I_fasor = fasor(12, 45) / (1j * omega * L)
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
