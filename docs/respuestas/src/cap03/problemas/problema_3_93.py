"""Problema 3.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): el circuito del ejemplo 3.11, a mano.

El circuito del ejemplo 3.11 (figura 3.34): 24 V (+ en S) y 4 Ω hasta A; 2 Ω de A a tierra (i1); de A a B, 2 Ω en
serie con la fuente controlada 3vo (+ del lado de B) y, por arriba, 1 Ω; de B a tierra, 8 Ω (i2) y 4 Ω (i3,
vo = vB). La rama de 2 Ω lleva (vA + 2vB)/2 de A a B; LCK en A y en B. Se toma el ejercicio 3.11 como el ejemplo
3.11, que el libro resuelve con PSpice.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vA                   vB
    A = np.array([[1/4 + 1/2 + 1/2 + 1, 2/2 - 1],               # nodo A
                  [-1 - 1/2,            1 + 1/8 + 1/4 - 2/2]])  # nodo B
    # fmt: on
    b = np.array([24 / 4, 0])
    vA, vB = np.linalg.solve(A, b)
    return {
        'i1 [A]': vA / 2,
        'i2 [A]': vB / 8,
        'i3 [A]': vB / 4,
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
