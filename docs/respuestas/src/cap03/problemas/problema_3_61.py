"""Problema 3.61 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): ganancia de corriente con una fuente controlada.

Figura 3.105: is entra al nodo A; 30 Ω de A a tierra (vo); 20 Ω de A a B; fuente controlada 5vo con el borne − en
B; 10 Ω de B a C y 40 Ω de C a tierra (io hacia abajo). Por lazos, con is = 1 A: i1 = is; LTK en los otros dos
lazos con vo = 30(i1 − i2); io = i3 y la ganancia es io/is = i3/i1.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1    i2    i3
    A = np.array([[1,    0,    0],    # fuente de corriente: i1 = is = 1 A
                  [-180, 200,  0],    # lazo 2, con vo = 30(i1 − i2)
                  [150,  -150, 50]])  # lazo 3
    # fmt: on
    b = np.array([1, 0, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'io/is': i3 / i1,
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
