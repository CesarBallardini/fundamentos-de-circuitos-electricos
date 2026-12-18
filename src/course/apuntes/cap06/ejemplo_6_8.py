"""Ejemplo 6.8 (Alexander y Sadiku, 3.ª ed., sección 6.4, pp. 228–229): tensión y energía de un inductor.

Por un inductor de 0.1 H circula i = 10t·e^(−5t) A. Con la regla del producto, v = L di/dt =
0.1(10 − 50t)e^(−5t) = e^(−5t)(1 − 5t) V, y w = Li²/2 = 5t²e^(−10t) J. La tensión se anula cuando la corriente pasa
por su máximo: se busca ese instante numéricamente.

Respuesta del libro: v = e^(−5t)(1 − 5t) V y w = 5t²e^(−10t) J.
"""

import math
import sys

from scipy import optimize


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 0.1  # H

    def v(t):
        return L * (10 - 50 * t) * math.exp(-5 * t)  # V, L di/dt

    return {
        'v(t) [V]': '$e^{-5t}(1-5t)$',
        'w(t) [J]': '$5t^2e^{-10t}$',
        't con v = 0 [s]': optimize.brentq(v, 0.05, 1.0, xtol=1e-14),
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
