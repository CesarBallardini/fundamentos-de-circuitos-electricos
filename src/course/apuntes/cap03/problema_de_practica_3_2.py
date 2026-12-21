"""Problema de práctica 3.2 (Alexander y Sadiku, 3.ª ed., sección 3.2, p. 88): nodal con una fuente controlada.

Circuito de la figura 3.6: fuente de 10 A que entra al nodo 1; 3 Ω del nodo 1 al nodo 2; 2 Ω del nodo 1 al nodo 3;
4 Ω del nodo 2 a tierra (corriente ix hacia abajo); 6 Ω del nodo 3 a tierra y una fuente controlada 4ix que lleva
corriente del nodo 3 al nodo 2.

Planteo: la LCK en los tres nodos con ix = v2/4, multiplicada por 6, por 12 y por 6.

Respuesta del libro: v1 = 80 V, v2 = −64 V, v3 = 156 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1  v2  v3
    A = np.array([[5,  -2, -3],  # nodo 1: (v1 − v2)/3 + (v1 − v3)/2 = 10, por 6
                  [4,  5,  0],   # nodo 2: (v1 − v2)/3 + 4ix = v2/4, con 4ix = v2, por 12
                  [3,  -6, -4]])  # nodo 3: (v1 − v3)/2 = v3/6 + 4ix, por 6
    # fmt: on
    b = np.array([60, 0, 0])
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
