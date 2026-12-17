"""Ejemplo 3.1 (Alexander y Sadiku, 3.ª ed., sección 3.2, pp. 84–85): análisis nodal con dos fuentes de corriente.

Circuito de la figura 3.3: nodo 1 con 2 Ω a tierra, nodo 2 con 6 Ω a tierra, 4 Ω entre los nodos 1 y 2, una
fuente de 5 A que lleva corriente del nodo 2 al nodo 1 y una de 10 A que entra al nodo 2 desde tierra.

Planteo por inspección, G·v = i: en la diagonal, la suma de las conductancias que tocan cada nodo; fuera de ella,
menos la conductancia común; a la derecha, las corrientes de fuente que entran a cada nodo (al nodo 1 entran 5 A;
al nodo 2, 10 − 5 = 5 A). Luego, las corrientes de rama del libro: i2 = (v1 − v2)/4 (del nodo 1 al 2),
i3 = v1/2 e i5 = v2/6 (hacia tierra).

Respuesta del libro: v1 = 13.33 V, v2 = 20 V, i2 = −1.6667 A, i3 = 6.666 A, i5 = 3.333 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1         v2
    A = np.array([[1/2 + 1/4, -1/4],        # nodo 1: v1/2 + (v1 − v2)/4 = 5
                  [-1/4,      1/4 + 1/6]])  # nodo 2: (v2 − v1)/4 + v2/6 = 10 − 5
    # fmt: on
    b = np.array([5, 5])
    v1, v2 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'i2 [A]': (v1 - v2) / 4,
        'i3 [A]': v1 / 2,
        'i5 [A]': v2 / 6,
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
