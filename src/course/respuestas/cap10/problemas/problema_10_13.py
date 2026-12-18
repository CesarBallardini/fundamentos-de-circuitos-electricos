"""Problema 10.13 (Alexander y Sadiku, 3.ª ed., sección 10.2): dos nodos con impedancias complejas.

Figura 10.62: fuente de 40∠30° V con −j2 Ω en serie hasta el nodo B; de B a tierra 3 Ω (tensión Vx); de B a C
una rama de 8 + j6 Ω; de C a tierra 10 Ω, y una fuente de 5∠0° A que entra en C.

LCK en B y en C con la matriz de admitancias de 2 × 2.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(40, math.radians(30))
    Z = 8 + 6j  # rama B–C
    # fmt: off
    #              VB                         VC
    A = np.array([[1 / (-2j) + 1 / 3 + 1 / Z, -1 / Z],         # nodo B
                  [-1 / Z,                     1 / Z + 1 / 10]])  # nodo C
    # fmt: on
    Vx, VC = np.linalg.solve(A, np.array([Vs / (-2j), 5]))
    return {
        'Vx [V]': Vx,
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
