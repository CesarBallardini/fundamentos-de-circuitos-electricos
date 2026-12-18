"""Problema 3.22 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente controlada en una rama a tierra.

Figura 3.71: 12 V (+ en S); 2 Ω de S a v1 (vo, + en S, así que vo = 12 − v1); 4 Ω de v1 a tierra; 3 A de v1 a v2
y 8 Ω de v1 a v2; de v2 baja 1 Ω en serie con la fuente controlada 5vo (− arriba), así que el nodo Y entre ellos
vale vY = −5vo. LCK en v1 y v2:
(v1 − 12)/2 + v1/4 + 3 + (v1 − v2)/8 = 0 y (v2 − v1)/8 − 3 + (v2 + 5(12 − v1))/1 = 0.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1               v2
    A = np.array([[1/2 + 1/4 + 1/8, -1/8],      # nodo v1
                  [-1/8 - 5,        1/8 + 1]])  # nodo v2
    # fmt: on
    b = np.array([12 / 2 - 3, 3 - 5 * 12])
    v1, v2 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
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
