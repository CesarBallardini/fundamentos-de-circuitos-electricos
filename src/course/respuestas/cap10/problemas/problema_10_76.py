"""Problema 10.76 (Alexander y Sadiku, 3.ª ed., sección 10.7): seguidor con realimentación por un resistor.

Figura 10.119: fuente de 2∠30° V con −j4 kΩ en serie hasta el nodo M; de M a P 10 kΩ; de P a tierra −j2 kΩ; un
seguidor copia VP en la salida, y de M a la salida 20 kΩ, por los que circula Io hacia la salida.

Con VP = Vo: nodo P, (VM − Vo)/10k = Vo/(−j2k); nodo M, (Vs − VM)/(−j4k) = (VM − Vo)/10k + (VM − Vo)/20k.
Io = (VM − Vo)/20k, en mA.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(2, math.radians(30))
    # fmt: off
    #              VM                                    Vo
    A = np.array([[1 / 10e3,                             -(1 / 10e3 + 1 / (-2e3j))],   # nodo P (VP = Vo)
                  [1 / (-4e3j) + 1 / 10e3 + 1 / 20e3,    -(1 / 10e3 + 1 / 20e3)]])     # nodo M
    # fmt: on
    VM, Vo = np.linalg.solve(A, np.array([0, Vs / (-4e3j)]))
    Io_mA = (VM - Vo) / 20e3 * 1e3
    return {
        'Vo [V]': Vo,
        'Io [mA]': Io_mA,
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
