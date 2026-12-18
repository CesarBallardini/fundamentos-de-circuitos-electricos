"""Ejemplo 9.11 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 394): tensión de salida con un divisor de impedancias.

Figura 9.25: vs = 20 cos(4t − 15°) V alimenta, a través de 60 Ω, el paralelo de 10 mF y 5 H; vo es la
tensión de ese paralelo. A 4 rad/s, −j25 Ω ∥ j20 Ω = j100 Ω, y Vo = Vs·j100/(60 + j100).

Respuesta del libro: vo = 17.15 cos(4t + 15.96°) V.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    omega = 4.0
    Zp = par(1 / (1j * omega * 10e-3), 1j * omega * 5)  # −j25 Ω ∥ j20 Ω = j100 Ω
    return {'Vo [V]': fasor(20, -15) * Zp / (60 + Zp)}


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
