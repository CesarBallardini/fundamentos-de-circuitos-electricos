"""Problema 14.76 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalamiento de un RLC en paralelo.

RLC en paralelo con 5 kΩ, 10 mH y 20 µF escalado con Km = 500 y Kf = 10⁵: R' = KmR, L' = (Km/Kf)L y C' = C/(KmKf).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Km, Kf = 500, 1e5
    return {"R' [Ω]": 5e3 * Km, "L' [H]": 10e-3 * Km / Kf, "C' [F]": 20e-6 / (Km * Kf)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
