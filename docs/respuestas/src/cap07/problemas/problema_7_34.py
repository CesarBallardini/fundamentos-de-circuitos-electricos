"""Problema 7.34 (Alexander y Sadiku, 3.ª ed., sección 7.4): derivadas de productos de funciones singulares.

a) u(t − 1)u(t + 1) = u(t − 1), cuya derivada es δ(t − 1); b) r(t − 6)u(t − 2) = r(t − 6), cuya derivada es
u(t − 6); c) la derivada de sen 4t·u(t − 3) es, por la regla del producto, 4 cos 4t·u(t − 3) + sen 4t·δ(t − 3), y
sen 4t·δ(t − 3) = sen 12·δ(t − 3).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    peso = math.sin(12.0)  # sen 4t en t = 3
    return {
        'a)': r'$\delta(t-1)$',
        'b)': '$u(t-6)$',
        'c)': rf'$4\cos(4t)\,u(t-3) {peso:.4g}\,\delta(t-3)$',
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
