"""Problema 3.2 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): dos nodos con fuentes de corriente.

Figura 3.51: nodo v1 con 10 Ω y 5 Ω a tierra; nodo v2 con 4 Ω a tierra y 3 A que entran; entre ellos, 2 Ω y una
fuente de 6 A que lleva corriente de v1 a v2. LCK en cada nodo (corrientes que salen = 0). v1 da cero: se
redondea a 12 decimales.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1                v2
    A = np.array([[1/10 + 1/5 + 1/2, -1/2],        # nodo v1: v1/10 + v1/5 + (v1 − v2)/2 + 6 = 0
                  [-1/2,             1/2 + 1/4]])  # nodo v2: (v2 − v1)/2 + v2/4 − 6 − 3 = 0
    # fmt: on
    b = np.array([-6, 6 + 3])
    v1, v2 = np.linalg.solve(A, b)
    return {
        'v1 [V]': round(v1, 12) + 0.0,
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
