"""Problema 10.17 (Alexander y Sadiku, 3.ª ed., sección 10.2): un puente de impedancias.

Figura 10.66: fuente de 100∠20° V en el nodo A; de A a B un inductor de j4 Ω y de B a tierra 3 Ω; de A a C un
resistor de 1 Ω y de C a tierra −j2 Ω; entre B y C, 2 Ω con la corriente Io de B hacia C.

LCK en B y en C (la tensión de A es la de la fuente); Io = (VB − VC)/2.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(100, math.radians(20))
    # fmt: off
    #              VB                       VC
    A = np.array([[1 / (4j) + 1 / 3 + 1 / 2,  -1 / 2],                    # nodo B
                  [-1 / 2,                  1 / 1 + 1 / (-2j) + 1 / 2]])  # nodo C
    # fmt: on
    VB, VC = np.linalg.solve(A, np.array([Vs / (4j), Vs / 1]))
    Io = (VB - VC) / 2
    return {
        'Io [A]': Io,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
