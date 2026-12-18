"""Problema 10.16 (Alexander y Sadiku, 3.ª ed., sección 10.2): tensión de un inductor entre dos nodos.

Figura 10.65: fuente de 2∠0° A que entra en el nodo A; de A a tierra 5 Ω; de A a B un inductor de j4 Ω, cuya
tensión es Vx = VA − VB; de B a tierra −j3 Ω, y una fuente de 3∠45° A que entra en B.

Matriz de admitancias de 2 × 2; las marcas de Vx están bajo el inductor, así que Vx = VA − VB.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I2 = cmath.rect(3, math.radians(45))
    # fmt: off
    #              VA             VB
    A = np.array([[1 / 5 + 1 / (4j), -1 / (4j)],              # nodo A
                  [-1 / (4j),        1 / (4j) + 1 / (-3j)]])  # nodo B
    # fmt: on
    VA, VB = np.linalg.solve(A, np.array([2, I2]))
    Vx = VA - VB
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
