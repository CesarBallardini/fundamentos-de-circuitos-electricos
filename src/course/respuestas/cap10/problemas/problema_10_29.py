"""Problema 10.29 (Alexander y Sadiku, 3.ª ed., sección 10.3): dos mallas con una rama común compleja.

Figura 10.77: malla 1: un resistor de 3 Ω, un inductor de j4 Ω, la rama común de 2 + j1 Ω y la fuente de 30∠20° V,
con el + a la izquierda (eleva la tensión en el sentido de I1); malla 2: 3 Ω, j2 Ω, −j6 Ω y la rama común.

Mallas horarias: (5 + j5)I1 − (2 + j1)I2 = 30∠20°; −(2 + j1)I1 + (5 − j3)I2 = 0.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(30, math.radians(20))
    Zm = 2 + 1j  # rama común
    # fmt: off
    #              I1              I2
    A = np.array([[3 + 4j + Zm,    -Zm],                    # malla 1
                  [-Zm,            Zm + 3 + 2j - 6j]])      # malla 2
    # fmt: on
    I1, I2 = np.linalg.solve(A, np.array([Vs, 0]))
    return {
        'I1 [A]': I1,
        'I2 [A]': I2,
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
