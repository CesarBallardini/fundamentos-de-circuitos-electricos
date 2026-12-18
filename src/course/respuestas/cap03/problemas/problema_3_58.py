"""Problema 3.58 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un círculo con un nodo central.

Figura 3.103: un círculo con un nodo central C y tres nodos en la circunferencia (P a la izquierda, Q a la derecha y
B abajo). Arcos de 30 Ω entre P y Q, P y B, Q y B; 10 Ω de P y de Q al centro; 120 V (+ en C) de C a B. Lazos
horarios i1 (izquierda), i2 (arriba) e i3 (derecha). LTK en los tres lazos; por simetría i2 = 0 (se redondea a
12 decimales) e i3 = −i1.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1       i2            i3
    A = np.array([[30 + 10, -10,          0],         # lazo 1
                  [-10,     30 + 10 + 10, -10],       # lazo 2
                  [0,       -10,          30 + 10]])  # lazo 3
    # fmt: on
    b = np.array([-120, 0, 120])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': round(i2, 12) + 0.0,
        'i3 [A]': i3,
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
