"""Problema 3.39 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos lazos con una fuente controlada.

Figura 3.85: en el lazo izquierdo, 10 V (+ arriba), 4 Ω y la fuente controlada 2Ix (+ a la derecha); 6 Ω central
con Ix hacia abajo (Ix = i1 − i2); en el lazo derecho, 2 Ω y 12 V (+ arriba). LTK con Ix escrita con las
corrientes de lazo: 8i1 − 4i2 = 10 y −6i1 + 8i2 = −12.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1         i2
    A = np.array([[4 + 6 - 2, -6 + 2],  # lazo 1: la fuente 2Ix pasa a la izquierda
                  [-6,        6 + 2]])  # lazo 2
    # fmt: on
    b = np.array([10, -12])
    i1, i2 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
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
