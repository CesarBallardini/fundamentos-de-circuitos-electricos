"""Ejemplo 3.8 (Alexander y Sadiku, 3.ª ed., sección 3.6, pp. 102–103): la matriz de conductancias por inspección.

Circuito de la figura 3.27: nodos v1 a v4. Fuente de 3 A que entra a v1 y 10 Ω de v1 a tierra; 5 Ω de v1 a v2;
1 A que sale de v2 hacia tierra; 8 Ω de v2 a v3 y de v3 a v4; 4 Ω de v3 a tierra; por arriba, 1 Ω y una fuente de
2 A que lleva corriente de v2 a v4; 2 Ω de v4 a tierra y una fuente de 4 A que entra a v4.

Planteo por inspección, G·v = i (siemens y amperes): en la diagonal, la suma de las conductancias de cada nodo;
fuera, menos la común; a la derecha, la suma de las corrientes de fuente que entran a cada nodo. El libro deja el
sistema planteado; aquí se resuelve.

Respuesta del libro: sólo el sistema; resolviéndolo, v1 = 13.90 V, v2 = 5.845 V, v3 = 3.348 V, v4 = 7.547 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1          v2               v3               v4
    A = np.array([[1/10 + 1/5, -1/5,            0,               0],                 # nodo 1
                  [-1/5,       1/5 + 1/8 + 1/1, -1/8,            -1/1],              # nodo 2
                  [0,          -1/8,            1/8 + 1/8 + 1/4, -1/8],              # nodo 3
                  [0,          -1/1,            -1/8,            1/8 + 1/2 + 1/1]])  # nodo 4
    # fmt: on
    b = np.array([3, -1 - 2, 0, 2 + 4])
    v1, v2, v3, v4 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
        'v4 [V]': v4,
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
