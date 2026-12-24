"""Ejemplo 9.15 (Alexander y Sadiku, 3.ª ed., sección 9.8, pp. 400–401): un puente de ca equilibrado.

Figura 9.37 a 2 kHz: Z1 = 1 kΩ, Z2 = 4.2 kΩ y Z3 = 1.5 MΩ en paralelo con 12 pF. El equilibrio,
Zx = (Z2/Z1)·Z3, da Zx; como serie, Rx es su parte real y Cx = −1/(ω·Im Zx); como paralelo, Rp = |Zx|²/Re Zx y
Cp = −Im Zx/(ω|Zx|²). Las impedancias van en MΩ. Con Vs = 10 V (la amplitud del listado de PSpice del libro),
V1 (sobre Z2) y V2 (sobre Zx, en serie o en paralelo) resultan iguales: el puente queda equilibrado.

Respuesta del libro: Zx = 5.993 − j1.356 MΩ; serie: 5.993 MΩ y 58.69 pF; paralelo: 6.3 MΩ y 2.857 pF (el libro
imprime 2.852 µF, una errata).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    omega = 2 * math.pi * 2e3
    Z3 = 1 / (1 / 1.5 + 1j * omega * 12e-12 * 1e6)  # 1.5 MΩ ∥ 12 pF, en MΩ
    Z1, Z2 = 1e-3, 4.2e-3  # 1 kΩ y 4.2 kΩ, en MΩ
    Zx = Z2 / Z1 * Z3  # equilibrio: Zx = (Z2/Z1)·Z3
    modulo2 = abs(Zx) ** 2
    Rs, Cs = Zx.real, -1 / (omega * Zx.imag * 1e6)  # serie, en MΩ y F
    Rp, Cp = modulo2 / Zx.real, -Zx.imag / (omega * modulo2 * 1e6)  # paralelo, en MΩ y F
    # Con Vs = 10 V (la amplitud del listado de PSpice del libro), los puntos medios quedan a la misma tensión.
    Vs = 10
    Z_serie = Rs + 1 / (1j * omega * Cs * 1e6)
    Z_paralelo = 1 / (1 / Rp + 1j * omega * Cp * 1e6)
    return {
        'Zx [MΩ]': Zx,
        'Rx serie [MΩ]': Rs,
        'Cx serie [pF]': Cs * 1e12,
        'Rx paralelo [MΩ]': Rp,
        'Cx paralelo [pF]': Cp * 1e12,
        'V1 [V]': Z2 / (Z1 + Z2) * Vs,
        'V2 serie [V]': Z_serie / (Z3 + Z_serie) * Vs,
        'V2 paralelo [V]': Z_paralelo / (Z3 + Z_paralelo) * Vs,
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
