"""Ejemplo 9.10 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 393): impedancia de entrada a 50 rad/s.

Figura 9.23: un capacitor de 2 mF en serie con el paralelo de dos ramas, 3 Ω + 10 mF y 0.2 H + 8 Ω.
A 50 rad/s son −j10 Ω, 3 − j2 Ω y 8 + j10 Ω.

Respuesta del libro: Zent = 3.22 − j11.07 Ω.
"""

import cmath
import math
import sys


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    omega = 50.0
    Z1 = 1 / (1j * omega * 2e-3)  # −j10 Ω
    Z2 = 3 + 1 / (1j * omega * 10e-3)  # 3 − j2 Ω
    Z3 = 1j * omega * 0.2 + 8  # 8 + j10 Ω
    return {'Zent [Ω]': Z1 + par(Z2, Z3)}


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
