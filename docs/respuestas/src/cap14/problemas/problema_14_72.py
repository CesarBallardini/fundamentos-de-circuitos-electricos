"""Problema 14.72 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar 4 mH y 20 µF a 1 H y 2 F.

(Km/Kf)·4 × 10⁻³ = 1 y 20 × 10⁻⁶/(KmKf) = 2: KmKf = 10⁻⁵ y Km/Kf = 250, así que Km = √(10⁻⁵·250) y
Kf = 10⁻⁵/Km.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    producto = 20e-6 / 2  # KmKf
    cociente = 1 / 4e-3  # Km/Kf
    Km = math.sqrt(producto * cociente)
    return {'Km': Km, 'Kf': producto / Km}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
