"""Problema de práctica 9.10 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 394): impedancia de entrada.

Figura 9.24 a ω = 10 rad/s: en serie con la entrada, 2 mF (−j50 Ω) y 20 Ω; después, 4 mF (−j25 Ω) en
derivación y, en paralelo con él, la rama de 2 H (j20 Ω) y 50 Ω. Zent = 20 − j50 + (−j25) ∥ (50 + j20).

Respuesta del libro: 32.38 − j73.76 Ω.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    omega = 10.0
    Z1 = 1 / (1j * omega * 2e-3)  # −j50 Ω
    Z2 = 1 / (1j * omega * 4e-3)  # −j25 Ω
    Z3 = 50 + 1j * omega * 2  # 50 + j20 Ω
    paralelo = Z2 * Z3 / (Z2 + Z3)
    return {'Z2 ∥ Z3 [Ω]': paralelo, 'Zent [Ω]': Z1 + 20 + paralelo}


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
