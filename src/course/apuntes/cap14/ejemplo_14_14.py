"""Ejemplo 14.14 (Alexander y Sadiku, 3.ª ed., sección 14.9, p. 651): escalamiento de un Butterworth de cuarto orden.

Figura 14.48a): pasabajas normalizado (ωc = 1 rad/s, resistencias de 1 Ω) cuya escalera tiene, en orden,
0.765 F, 1.848 H, 1.848 F y 0.765 H; el libro llama L1 y C2 a los elementos de 1.848 y L2 y C1 a los de 0.765.
Para llevarlo a 50 kHz con resistencias de 10 kΩ: Kf = 2π·50 × 10³ = π × 10⁵ y Km = 10⁴, y con (14.86)
L' = (Km/Kf)L y C' = C/(KmKf).

Respuesta del libro: L1' = 58.82 mH, L2' = 24.35 mH, C1' = 243.5 pF, C2' = 588.2 pF.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Kf = 2 * math.pi * 50e3
    Km = 10e3 / 1
    return {
        'Km': Km,
        'Kf': Kf,
        "L1' [mH]": Km / Kf * 1.848 * 1e3,
        "L2' [mH]": Km / Kf * 0.765 * 1e3,
        "C1' [pF]": 0.765 / (Km * Kf) * 1e12,
        "C2' [pF]": 1.848 / (Km * Kf) * 1e12,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
