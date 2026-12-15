"""Ejemplo 9.9 (Alexander y Sadiku, 3.ª ed., sección 9.5, p. 389): un circuito RC serie.

Figura 9.16: vs = 10 cos 4t V en serie con 5 Ω y 0.1 F; v es la tensión del capacitor. A ω = 4 rad/s el
capacitor es −j2.5 Ω: I = Vs/(5 − j2.5) y V = I·(−j2.5).

Respuesta del libro: i = 1.789 cos(4t + 26.57°) A, v = 4.47 cos(4t − 63.43°) V.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    omega = 4.0
    Zc = 1 / (1j * omega * 0.1)  # −j2.5 Ω
    I_fasor = 10 / (5 + Zc)
    return {'I [A]': I_fasor, 'V [V]': I_fasor * Zc}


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
