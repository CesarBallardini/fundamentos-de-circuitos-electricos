"""Problema 10.31 (Alexander y Sadiku, 3.ª ed., sección 10.3): tres mallas en escalera.

Figura 10.79: fuente de 100∠120° V con 80 Ω en serie hasta el nodo A; de A a tierra −j40 Ω; de A a B j60 Ω
(corriente Io); de B a tierra −j40 Ω; de B a C 20 Ω, y en C una fuente de 60∠−30° V.

Tres mallas horarias; Io es la corriente de la malla central.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V1 = cmath.rect(100, math.radians(120))
    V2 = cmath.rect(60, math.radians(-30))
    # fmt: off
    #              I1          I2                  I3
    A = np.array([[80 - 40j,   40j,                0],            # malla 1
                  [40j,        -40j + 60j - 40j,   40j],          # malla 2
                  [0,          40j,                -40j + 20]])   # malla 3
    # fmt: on
    I1, Io, I3 = np.linalg.solve(A, np.array([V1, 0, -V2]))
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
