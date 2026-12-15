"""Problema 14.73 (Alexander y Sadiku, 3.ª ed., sección 14.9): valores originales de un circuito escalado.

Escalados con Km = 800 y Kf = 1000 dan 12 kΩ, 40 µH y 300 nF. Se invierten R' = KmR, L' = (Km/Kf)L y C' = C/(KmKf).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Km, Kf = 800, 1000
    return {'R [Ω]': 12e3 / Km, 'L [H]': 40e-6 * Kf / Km, 'C [F]': 300e-9 * Km * Kf}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
