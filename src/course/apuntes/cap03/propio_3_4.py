"""Ejemplo propio 3.4 (apuntes del capítulo 3, sección 3.5): tres lazos con un superlazo.

Línea inferior a tierra (nodo 0) y nodos superiores a, b, c, d en fila: 36 V de 0 a a (+ en a); 2 Ω de a a b; fuente
de 2 A de 0 hacia b; 4 Ω de b a c; 6 Ω de c a 0; 4 Ω de c a d; 8 Ω de d a 0. Lazos horarios i1, i2, i3.

Planteo: la fuente de 2 A, compartida por los lazos 1 y 2, da i2 − i1 = 2; LTK en el superlazo y en el lazo 3.

Resultado de los apuntes: i1 = 2 A, i2 = 4 A, i3 = 1.333 A; vb = 32 V, vc = 16 V, vd = 10.67 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2   i3
    A = np.array([[-1, 1,   0],    # fuente de 2 A: i2 − i1 = 2
                  [2,  10,  -6],   # superlazo: −36 + 2i1 + 4i2 + 6(i2 − i3) = 0
                  [0,  -6,  18]])  # lazo 3: 6(i3 − i2) + 4i3 + 8i3 = 0
    # fmt: on
    b = np.array([2, 36, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'vb [V]': 36 - 2 * i1,
        'vc [V]': 6 * (i2 - i3),
        'vd [V]': 8 * i3,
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
