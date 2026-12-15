"""Problema 6.39 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente de un inductor a partir de su tensión.

Inductor de 200 mH con v = 3t² + 2t + 4 V para t > 0 e i(0) = 1 A. i(t) = i(0) + (1/L)∫₀ᵗ v dτ =
1 + (t³ + t² + 4t)/0.2 = 5t³ + 5t² + 20t + 1 A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 0.2  # H
    c3, c2, c1 = 3 / 3 / L, 2 / 2 / L, 4 / L  # coeficientes de t³, t² y t
    return {'i(t) [A]': f'${c3:g}t^3+{c2:g}t^2+{c1:g}t+1$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
