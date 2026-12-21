"""Problema de práctica 3.8 (Alexander y Sadiku, 3.ª ed., sección 3.6, p. 103): la matriz nodal por inspección.

Circuito de la figura 3.28: nodos v1 a v4. 10 Ω de v1 a tierra; 5 Ω de v1 a v2; 1 Ω de v1 a v3 y 4 Ω de v3 a v4
por arriba; fuente de 1 A de v3 hacia v2; fuente de 2 A de tierra hacia v2; 2 Ω de v4 a tierra y fuente de 3 A de
tierra hacia v4.

Planteo por inspección, G·v = i (siemens y amperes): en la diagonal, la suma de las conductancias de cada nodo;
fuera, menos la común; a la derecha, la suma de las corrientes de fuente que entran a cada nodo. El libro pide
sólo el sistema; aquí además se resuelve.

Respuesta del libro: sólo el sistema, G = [1.3 −0.2 −1 0; −0.2 0.2 0 0; −1 0 1.25 −0.25; 0 0 −0.25 0.75] e
i = [0; 3; −1; 3]; resolviéndolo, v1 = 12.35 V, v2 = 27.35 V, v3 = 10.59 V, v4 = 7.529 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1               v2     v3        v4
    A = np.array([[1/10 + 1/5 + 1, -1/5,  -1,       0],          # nodo 1
                  [-1/5,           1/5,   0,        0],          # nodo 2
                  [-1,             0,     1 + 1/4,  -1/4],       # nodo 3
                  [0,              0,     -1/4,     1/4 + 1/2]])  # nodo 4
    # fmt: on
    b = np.array([0, 2 + 1, -1, 3])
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
