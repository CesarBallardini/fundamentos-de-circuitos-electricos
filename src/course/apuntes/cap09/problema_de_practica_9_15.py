"""Problema de práctica 9.15 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 402): un puente equilibrado a 6 MHz.

Figura 9.37: Z1 = 4.8 kΩ, Z2 = 10 Ω en serie con 0.25 µH, Z3 = 12 kΩ, f = 6 MHz. El equilibrio,
Zx = (Z3/Z1)·Z2 = 2.5·Z2, da Rx = Re Zx y Lx = Im Zx/ω. Con Vs = 10 V (dato supuesto), V1 (sobre Z2) y V2
(sobre Zx) resultan iguales: el puente queda equilibrado.

Respuesta del libro: un resistor de 25 Ω en serie con un inductor de 0.625 µH.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    omega = 2 * math.pi * 6e6
    Z1, Z3 = 4.8e3, 12e3
    Z2 = 10 + 1j * omega * 0.25e-6
    Zx = Z3 / Z1 * Z2
    Vs = 10  # dato supuesto: el equilibrio no depende de la fuente
    return {
        'Zx [Ω]': Zx,
        'Rx [Ω]': Zx.real,
        'Lx [µH]': Zx.imag / omega * 1e6,
        'V1 [V]': Z2 / (Z1 + Z2) * Vs,
        'V2 [V]': Zx / (Z3 + Zx) * Vs,
    }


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
