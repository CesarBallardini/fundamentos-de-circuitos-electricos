"""Problema 14.74 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalamiento con Km = 100 y Kf = 10⁶.

R1 = 3 Ω, R2 = 10 Ω, L = 2 H y C = 0.1 F escalados con Km = 100 y Kf = 10⁶: R' = KmR, L' = (Km/Kf)L y C' = C/(KmKf).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Km, Kf = 100, 1e6
    return {"R1' [Ω]": 3 * Km, "R2' [Ω]": 10 * Km, "L' [H]": 2 * Km / Kf, "C' [F]": 0.1 / (Km * Kf)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
