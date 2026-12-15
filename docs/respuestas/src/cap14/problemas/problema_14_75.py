"""Problema 14.75 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalamiento con Km = 10 y Kf = 10⁵.

R = 20 Ω, L = 4 H y C = 1 F escalados con Km = 10 y Kf = 10⁵: R' = KmR, L' = (Km/Kf)L y C' = C/(KmKf).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Km, Kf = 10, 1e5
    return {"R' [Ω]": 20 * Km, "L' [H]": 4 * Km / Kf, "C' [F]": 1 / (Km * Kf)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
