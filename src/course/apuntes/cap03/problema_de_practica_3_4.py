"""Problema de práctica 3.4 (Alexander y Sadiku, 3.ª ed., sección 3.3, p. 93): un supernodo de tres nodos.

Circuito de la figura 3.14: fuente de 10 V del nodo 1 (+) al nodo 2; fuente controlada 5i del nodo 2 (−) al nodo 3
(+); 6 Ω entre los nodos 1 y 3 por arriba; a tierra, 2 Ω en el nodo 1 (corriente i hacia abajo), 4 Ω en el nodo 2
y 3 Ω en el nodo 3.

Planteo: las dos fuentes encadenadas forman el supernodo {1, 2, 3}: una LCK (multiplicada por 12) y dos
restricciones, v1 − v2 = 10 y v3 − v2 = 5i, con i = v1/2.

Respuesta del libro: v1 = 3.043 V, v2 = −6.956 V, v3 = 0.6522 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1    v2  v3
    A = np.array([[6,    3,  4],   # supernodo: v1/2 + v2/4 + v3/3 = 0, por 12
                  [1,    -1, 0],   # fuente de 10 V: v1 − v2 = 10
                  [-2.5, -1, 1]])  # fuente controlada: v3 − v2 = 5i = 2.5 v1
    # fmt: on
    b = np.array([0, 10, 0])
    v1, v2, v3 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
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
