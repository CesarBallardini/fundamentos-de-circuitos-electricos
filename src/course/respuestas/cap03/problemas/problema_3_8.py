"""Problema 3.8 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente de tensión controlada.

Figura 3.57: 2 Ω del nodo A a tierra (vo = vA); 3 Ω de A a B; de B baja una fuente de 3 V (+ en B) en serie con
1 Ω; 5 Ω de B a C, nodo fijado por la fuente controlada 4vo (+ en C). LCK en A y en B, con vC = 4vA y la corriente
de la rama de 3 V igual a (vB − 3)/1:
vA/2 + (vA − vB)/3 = 0 y (vB − vA)/3 + (vB − 3)/1 + (vB − 4vA)/5 = 0.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vA          vB
    A = np.array([[1/2 + 1/3,  -1/3],            # nodo A
                  [-1/3 - 4/5, 1/3 + 1 + 1/5]])  # nodo B, con vC = 4vA
    # fmt: on
    b = np.array([0, 3])
    vA, vB = np.linalg.solve(A, b)
    return {
        'vo [V]': vA,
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
