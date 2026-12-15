"""Problema 6.36 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión, potencia y energía de un inductor.

Inductor de 12 mH con i = 30t·e^(−2t) A para t ≥ 0. Con la regla del producto, v = L di/dt =
0.36(1 − 2t)e^(−2t) V; p = v·i y w = Li²/2 en t = 1 s.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 12e-3  # H
    a = L * 30  # V, coeficiente de (1 − 2t)e^(−2t)
    i1 = 30 * math.exp(-2.0)  # A en t = 1 s
    v1 = a * (1 - 2) * math.exp(-2.0)  # V en t = 1 s
    return {'a) v(t) [V]': f'${a:g}(1-2t)e^{{-2t}}$', 'b) p(1 s) [W]': v1 * i1, 'c) w(1 s) [J]': 0.5 * L * i1**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
