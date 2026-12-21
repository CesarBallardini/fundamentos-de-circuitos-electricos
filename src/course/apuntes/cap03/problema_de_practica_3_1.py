"""Problema de práctica 3.1 (Alexander y Sadiku, 3.ª ed., sección 3.2, p. 85): nodal con dos fuentes de corriente.

Circuito de la figura 3.4: fuente de 1 A que entra al nodo 1; 2 Ω del nodo 1 a tierra; 6 Ω del nodo 1 al nodo 2;
7 Ω del nodo 2 a tierra y una fuente de 4 A que saca corriente del nodo 2 hacia tierra.

Planteo: la LCK en los dos nodos, multiplicada por 6 y por 42 para dejar coeficientes enteros.

Respuesta del libro: v1 = −2 V, v2 = −14 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1  v2
    A = np.array([[4,  -1],   # nodo 1: v1/2 + (v1 − v2)/6 = 1, por 6
                  [-7, 13]])  # nodo 2: (v2 − v1)/6 + v2/7 = −4, por 42
    # fmt: on
    b = np.array([6, -168])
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
