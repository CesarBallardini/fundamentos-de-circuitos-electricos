"""Ejemplo propio 9.3 (apuntes del capítulo 9, sección 9.5): la impedancia serie de una línea de 132 kV.

Datos supuestos: línea de 80 km con 0.12 Ω/km y 0.40 Ω/km a 50 Hz entre las barras del ejemplo propio 9.1,
VA = 107.78∠0° kV y VB = 105.2∠−12° kV. Z = 80·(0.12 + j0.40) Ω, L = X/ω, Y = 1/Z = G + jB,
I = (VA − VB)/Z, VR = R·I y VX = jX·I.

Resultado de los apuntes: Z = 9.6 + j32 Ω = 33.41∠73.30° Ω, 1.273 mH/km, G = 8.601 mS, B = −28.67 mS,
I = 670.8∠4.13° A, VR = 6.44∠4.13° kV, VX = 21.46∠94.13° kV.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    omega = 2 * math.pi * 50
    Z = (0.12 + 0.40j) * 80
    Y = 1 / Z
    VA = fasor(math.sqrt(2) * 132e3 / math.sqrt(3), 0)
    VB = fasor(105.2e3, -12)
    I_fasor = (VA - VB) / Z
    return {
        'Z [Ω]': Z,
        'L por km [mH/km]': 0.40 / omega * 1e3,
        'L total [mH]': Z.imag / omega * 1e3,
        'X/R': Z.imag / Z.real,
        'G [mS]': Y.real * 1e3,
        'B [mS]': Y.imag * 1e3,
        'I [A]': I_fasor,
        'VR [kV]': Z.real * I_fasor / 1e3,
        'VX [kV]': 1j * Z.imag * I_fasor / 1e3,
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
