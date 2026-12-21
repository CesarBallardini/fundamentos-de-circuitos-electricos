"""Problema de práctica 3.10 (Alexander y Sadiku, 3.ª ed., sección 3.8, p. 106): tensiones de nodo con el simulador.

Circuito de la figura 3.33: fuente de 2 A que lleva corriente del nodo 1 al nodo 2; 30 Ω y 60 Ω del nodo 1 a tierra;
50 Ω y 25 Ω del nodo 2 a tierra; 100 Ω del nodo 2 al nodo 3 y fuente de 200 V del nodo 3 a tierra (+ en el nodo 3).

Planteo: V3 = 200 V es dato; la LCK en los nodos 1 y 2, multiplicadas por 60 y por 100.

Respuesta del libro: V1 = 240 V (errata: debe decir V1 = −40 V), V2 = 57.14 V, V3 = 200 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    V3 = 200
    # fmt: off
    #              V1  V2
    A = np.array([[3,  0],   # nodo 1: V1/30 + V1/60 = −2, por 60
                  [0,  7]])  # nodo 2: V2/50 + V2/25 + (V2 − V3)/100 = 2, por 100
    # fmt: on
    b = np.array([-120, 200 + V3])
    V1, V2 = np.linalg.solve(A, b)
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
        'V3 [V]': V3,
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
