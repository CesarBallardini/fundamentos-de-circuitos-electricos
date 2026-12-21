"""Ejemplo propio 3.6 (apuntes del capítulo 3, sección 3.7): el mismo circuito por los dos métodos.

Escalera: fuente de 30 V de la referencia (nodo 0) al nodo a (+ en a); 2 Ω de a al nodo 1; 4 Ω del nodo 1 a la
referencia; 8 Ω del nodo 1 al nodo 2; 6 Ω y 12 Ω en paralelo del nodo 2 a la referencia. Lazos horarios: i1 (fuente,
2 Ω, 4 Ω), i2 (4 Ω, 8 Ω, 6 Ω), i3 (6 Ω, 12 Ω).

Planteo: por análisis nodal, dos ecuaciones (va = 30 V es dato); por análisis de lazo, tres. Las dos soluciones se
comparan: v1 = 4(i1 − i2) y v2 = 12·i3.

Resultado de los apuntes: v1 = 18 V, v2 = 6 V; i1 = 6 A, i2 = 1.5 A, i3 = 0.5 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea los dos sistemas, los resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1                 v2
    G = np.array([[1/2 + 1/4 + 1/8, -1/8],               # nodo 1
                  [-1/8,             1/8 + 1/6 + 1/12]])  # nodo 2
    #              i1  i2  i3
    R = np.array([[6,  -4, 0],    # lazo 1: −30 + 2i1 + 4(i1 − i2) = 0
                  [-4, 18, -6],   # lazo 2: 4(i2 − i1) + 8i2 + 6(i2 − i3) = 0
                  [0,  -6, 18]])  # lazo 3: 6(i3 − i2) + 12i3 = 0
    # fmt: on
    v1, v2 = np.linalg.solve(G, np.array([30 / 2, 0]))
    i1, i2, i3 = np.linalg.solve(R, np.array([30, 0, 0]))
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'i1 [A]': i1,
        'i2 [A]': i2,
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
