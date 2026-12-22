"""Problema de práctica 1.5 (Alexander y Sadiku, 3.ª ed., sección 1.5, p. 13): otras dos leyes del elemento.

La corriente i = 5 cos 60πt A entra por el terminal + del elemento, y se pide p = v·i en t = 5 ms para
a) v = 2i V y b) v = 10 + 5∫₀ᵗ i dt V. La integral vale (5/(60π)) sen 60πt; el programa la calcula en forma
numérica con scipy.integrate.quad.

Respuesta del libro: a) 17.27 W, b) 29.7 W.
"""

import math
import sys

from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    t = 5e-3  # s
    w = 60 * math.pi  # rad/s

    def corriente(x):
        return 5 * math.cos(w * x)  # A

    i = corriente(t)
    v_a = 2 * i
    integral, _ = quad(corriente, 0.0, t)  # C
    v_b = 10 + 5 * integral
    return {'a) p [W]': v_a * i, 'b) v [V]': v_b, 'b) p [W]': v_b * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
