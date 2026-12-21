"""Problema de práctica 3.3 (Alexander y Sadiku, 3.ª ed., sección 3.3, p. 90): un supernodo con dos resistores.

Circuito de la figura 3.11: fuente de 7 V (terminal + arriba) y 4 Ω hasta el nodo a; 3 Ω del nodo a a tierra
(tensión v); fuente de 3 V del nodo a (−) al nodo b (+); 2 Ω (corriente i hacia abajo) y 6 Ω del nodo b a tierra.

Planteo: el supernodo {a, b}: su LCK, multiplicada por 12, y la restricción de la fuente de 3 V, vb − va = 3.

Respuesta del libro: v = −0.2 V, i = 1.4 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              va  vb
    A = np.array([[7,  8],   # supernodo: (va − 7)/4 + va/3 + vb/2 + vb/6 = 0, por 12
                  [-1, 1]])  # fuente de 3 V: vb − va = 3
    # fmt: on
    b = np.array([21, 3])
    va, vb = np.linalg.solve(A, b)
    return {
        'v [V]': va,
        'i [A]': vb / 2,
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
