"""Problema 3.13 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una rama con fuente de tensión entre dos nodos.

Figura 3.62: 8 Ω de v1 a tierra; de v1 a v2, 2 Ω en serie con una fuente de 2 V (+ del lado de v1); 4 Ω de v2 a
tierra y 3 A que entran a v2. La corriente de la rama serie, de v1 a v2, es (v1 − v2 − 2)/2. LCK en v1 y v2:
v1/8 + (v1 − v2 − 2)/2 = 0 y v2/4 − (v1 − v2 − 2)/2 − 3 = 0.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1         v2
    A = np.array([[1/8 + 1/2, -1/2],        # nodo v1
                  [-1/2,      1/4 + 1/2]])  # nodo v2
    # fmt: on
    b = np.array([1, 3 - 1])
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
