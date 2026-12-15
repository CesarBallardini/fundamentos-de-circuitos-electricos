"""Problema 6.60 (Alexander y Sadiku, 3.ª ed., sección 6.5): dos inductores en paralelo con una fuente de tensión.

Figura 6.82: una fuente 4e^(−2t) V en paralelo con 3 H y 5 H; io(0) = 2 A en el de 5 H. vo es la tensión de la
fuente, e io = io(0) + (1/5)∫₀ᵗ vo dτ = 2 + (4/(2·5))(1 − e^(−2t)).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 5.0  # H
    a = 4 / 2 / L  # A, (1/L)∫₀ᵗ 4e^(−2τ) dτ = a(1 − e^(−2t))
    return {'vo(t) [V]': f'${4:g}e^{{-2t}}$', 'io(t) [A]': f'${2 + a:g}-{a:g}e^{{-2t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
