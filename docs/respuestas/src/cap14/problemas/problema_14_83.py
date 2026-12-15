"""Problema 14.83 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar un filtro Sallen-Key.

Sallen-Key con 10 kΩ, 20 kΩ, 1 µF (a la salida) y 5 µF (a tierra), escalado con Km = 100 y Kf = 10⁵:
R' = KmR y C' = C/(KmKf); el amplificador no cambia.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Km, Kf = 100, 1e5
    return {
        "R1' [Ω]": 10e3 * Km,
        "R2' [Ω]": 20e3 * Km,
        "C1' [F]": 1e-6 / (Km * Kf),
        "C2' [F]": 5e-6 / (Km * Kf),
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
