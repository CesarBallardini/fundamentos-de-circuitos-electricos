"""Problema de práctica 9.14 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 398): un desfasador RL de dos etapas.

Figura 9.36 a 5 kHz: 1 mH en serie, 10 Ω en derivación, 2 mH en serie y 50 Ω en derivación, sobre el que se
toma la salida. Z = 10 ∥ (j62.83 + 50) es lo que ve el nodo intermedio; Vo/Vi = Z/(j31.42 + Z) · 50/(j62.83 + 50).

Respuesta del libro: 0.172, 120.4°, de atraso.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    omega = 2 * math.pi * 5e3
    ZL1, ZL2 = 1j * omega * 1e-3, 1j * omega * 2e-3
    Z = 10 * (ZL2 + 50) / (10 + ZL2 + 50)
    H = Z / (ZL1 + Z) * 50 / (ZL2 + 50)
    return {'Z [Ω]': Z, 'Vo [V]': H, 'atraso [°]': -math.degrees(cmath.phase(H))}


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
