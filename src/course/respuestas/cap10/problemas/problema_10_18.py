"""Problema 10.18 (Alexander y Sadiku, 3.ª ed., sección 10.2): tres nodos y una fuente controlada por tensión.

Figura 10.67: fuente de 4∠45° A que entra en el nodo A; de A a tierra 2 Ω (tensión Vx); de A a B una rama de
8 + j6 Ω; una fuente controlada 2Vx que entra en B; de B a tierra −j1 Ω; de B a C una rama de 4 + j5 Ω, y de C a
tierra −j2 Ω, con la tensión Vo.

LCK en A, B y C; el término 2VA de la fuente controlada pasa a la matriz, en la fila de B.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is = cmath.rect(4, math.radians(45))
    Y1 = 1 / (8 + 6j)  # rama A–B
    Y2 = 1 / (4 + 5j)  # rama B–C
    # fmt: off
    #              VA              VB                     VC
    A = np.array([[1 / 2 + Y1,     -Y1,                   0],                  # nodo A
                  [-Y1 - 2,        Y1 + 1 / (-1j) + Y2,   -Y2],                # nodo B (entra 2·VA)
                  [0,              -Y2,                   Y2 + 1 / (-2j)]])    # nodo C
    # fmt: on
    VA, VB, Vo = np.linalg.solve(A, np.array([Is, 0, 0]))
    return {
        'Vo [V]': Vo,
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
