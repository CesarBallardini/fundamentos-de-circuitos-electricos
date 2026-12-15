"""Problema 10.37 (Alexander y Sadiku, 3.ª ed., sección 10.3): corrientes de los cables de una carga en delta.

Figura 10.82: dos fuentes apiladas a la izquierda, 120∠−90° V arriba (+ arriba) y 120∠−30° V abajo (+ abajo),
alimentan por tres cables (superior, medio e inferior) una carga en delta de tres impedancias iguales,
Z = 80 − j35 Ω, entre los cables T–M, M–B y T–B.

Mallas horarias IA, IB (las dos de la izquierda) e IC (la derecha); las corrientes de los cables, hacia la
derecha, son I1 = IA, I2 = IB − IA e I3 = −IB, que suman cero.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Z = 80 - 35j
    Va = cmath.rect(120, math.radians(-90))
    Vb = cmath.rect(120, math.radians(-30))
    # fmt: off
    #              IA     IB     IC
    A = np.array([[Z,     0,     -Z],         # malla A
                  [0,     Z,     -Z],         # malla B
                  [-Z,    -Z,    3 * Z]])     # malla C
    # fmt: on
    IA, IB, IC = np.linalg.solve(A, np.array([Va, -Vb, 0]))
    return {
        'I1 [A]': IA,
        'I2 [A]': IB - IA,
        'I3 [A]': -IB,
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
