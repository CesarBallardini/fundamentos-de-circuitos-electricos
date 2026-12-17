"""Problema 3.17 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente de corriente controlada por corriente.

Figura 3.66: el nodo T (conductor superior) tiene 4 Ω hacia A, 2 Ω hacia B y 8 Ω a tierra; 60 V (+ en A); 10 Ω
de A a B; una fuente controlada 3io que entra a B; io sube por el 4 Ω hacia T, io = (60 − vT)/4. El enunciado pide
i1 y la figura sólo marca io: se toma i1 = io. LCK en T y en B:
(vT − 60)/4 + (vT − vB)/2 + vT/8 = 0 y (vB − vT)/2 + (vB − 60)/10 − 3io = 0.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vT               vB
    A = np.array([[1/4 + 1/2 + 1/8, -1/2],         # nodo T
                  [-1/2 + 3/4,      1/2 + 1/10]])  # nodo B: entra 3io = 3(60 − vT)/4
    # fmt: on
    b = np.array([60 / 4, 60 / 10 + 3 * 60 / 4])
    vT, vB = np.linalg.solve(A, b)
    return {
        'i1 [A]': (60 - vT) / 4,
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
