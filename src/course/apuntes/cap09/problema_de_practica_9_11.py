"""Problema de práctica 9.11 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 394): un divisor de tensión.

Figura 9.27: 10 cos(10t + 75°) V alimenta 0.5 H en paralelo con 10 Ω, en serie con 1/20 F, sobre el que
se toma vo. A ω = 10 rad/s: j5 ∥ 10 = 2 + j4 Ω y el capacitor −j2 Ω; Vo = −j2/(2 + j4 − j2) · Vs.

Respuesta del libro: vo(t) = 7.071 cos(10t − 60°) V.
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
    ZL = 1j * omega * 0.5  # j5 Ω
    Zp = ZL * 10 / (ZL + 10)  # 2 + j4 Ω
    Zc = 1 / (1j * omega / 20)  # −j2 Ω
    return {'Zp [Ω]': Zp, 'Vo [V]': Zc / (Zp + Zc) * fasor(10, 75)}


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
