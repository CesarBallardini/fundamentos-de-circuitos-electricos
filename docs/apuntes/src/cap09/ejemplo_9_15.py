"""Ejemplo 9.15 (Alexander y Sadiku, 3.ª ed., sección 9.8, pp. 400–401): un puente de ca equilibrado.

Figura 9.37 a 2 kHz: Z1 = 1 kΩ, Z2 = 4.2 kΩ y Z3 = 1.5 MΩ en paralelo con 12 pF. El equilibrio,
Zx = (Z2/Z1)·Z3, da Zx; como serie, Rx es su parte real y Cx = −1/(ω·Im Zx); como paralelo, Rp = |Zx|²/Re Zx y
Cp = −Im Zx/(ω|Zx|²). Las impedancias van en MΩ.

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
    return {
        'Zx [MΩ]': Zx,
        'Rx serie [MΩ]': Zx.real,
        'Cx serie [pF]': -1 / (omega * Zx.imag * 1e6) * 1e12,
        'Rx paralelo [MΩ]': modulo2 / Zx.real,
        'Cx paralelo [pF]': -Zx.imag / (omega * modulo2 * 1e6) * 1e12,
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
