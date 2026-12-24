"""Problema de práctica 10.16 (Alexander y Sadiku, 3.ª ed., sección 10.9, p. 441): frecuencia de un oscilador.

Oscilador de puente de Wien de la figura 10.42 con R1 = R2 = 2.5 kΩ y C1 = C2 = 1 nF.

Planteo: con resistores y capacitores iguales, (10.14) da fo = 1/(2πRC). Comprobación: la red de Wien en fo, con
Zs = R + 1/(jωC) y Zp = R ∥ 1/(jωC), entrega V2/Vo = Zp/(Zs + Zp) = 1/3, real y positivo.

Respuesta del libro: 63.66 kHz.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, C = 2.5e3, 1e-9
    fo = 1 / (2 * math.pi * R * C)
    w = 2 * math.pi * fo
    Zs = R + 1 / (1j * w * C)
    Zp = 1 / (1 / R + 1j * w * C)
    return {'RC [µs]': R * C * 1e6, 'fo [kHz]': fo / 1e3, 'V2/Vo en fo': Zp / (Zs + Zp)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
