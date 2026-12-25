"""Ejemplo 14.14 (Alexander y Sadiku, 3.ª ed., sección 14.9, p. 651): escalamiento de un Butterworth de cuarto orden.

Figura 14.48a): pasabajas normalizado (ωc = 1 rad/s, resistencias de 1 Ω) cuya escalera tiene, en orden,
0.765 F, 1.848 H, 1.848 F y 0.765 H; el libro llama L1 y C2 a los elementos de 1.848 y L2 y C1 a los de 0.765.
Para llevarlo a 50 kHz con resistencias de 10 kΩ: Kf = 2π·50 × 10³ = π × 10⁵ y Km = 10⁴, y con (14.86)
L' = (Km/Kf)L y C' = C/(KmKf). Comprobación: el módulo de H = Vo/Vs de la escalera escalada en 50 y en 100 kHz,
que debe ser el del prototipo en 1 y en 2 rad/s.

Respuesta del libro: L1' = 58.82 mH, L2' = 24.35 mH, C1' = 243.5 pF, C2' = 588.2 pF.
"""

import math
import sys


def h_escalera(omega, r, c1, l1, c2, l2):
    """Vo/Vs de la escalera de la figura 14.48: r en serie, c1 a tierra, l1 en serie, c2 a tierra, l2 y la carga r."""
    s = 1j * omega
    z = l2 * s + r  # l2 con la carga
    zc2 = 1 / (c2 * s + 1 / z)  # c2 en paralelo
    z1 = l1 * s + zc2
    zc1 = 1 / (c1 * s + 1 / z1)  # c1 en paralelo
    v1 = zc1 / (r + zc1)
    return v1 * (zc2 / z1) * (r / z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Kf = 2 * math.pi * 50e3
    Km = 10e3 / 1
    escalados = (10e3, 0.765 / (Km * Kf), Km / Kf * 1.848, 1.848 / (Km * Kf), Km / Kf * 0.765)
    return {
        'Km': Km,
        'Kf': Kf,
        "L1' [mH]": Km / Kf * 1.848 * 1e3,
        "L2' [mH]": Km / Kf * 0.765 * 1e3,
        "C1' [pF]": 0.765 / (Km * Kf) * 1e12,
        "C2' [pF]": 1.848 / (Km * Kf) * 1e12,
        '|H| en 50 kHz': abs(h_escalera(2 * math.pi * 50e3, *escalados)),
        '|H| en 100 kHz': abs(h_escalera(2 * math.pi * 100e3, *escalados)),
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
