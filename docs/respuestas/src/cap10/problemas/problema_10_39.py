"""Problema 10.39 (Alexander y Sadiku, 3.ª ed., sección 10.3): tres mallas con un puente.

Figura 10.84: fuente de 12∠64° V con 20 Ω en serie hasta el nodo A; de A a B −j15 Ω; de B a C j16 Ω; de C a
tierra −j25 Ω; de B a tierra 8 Ω (corriente Ix, hacia abajo), y de A a C un resistor de 10 Ω por arriba.

Tres mallas horarias: I1 (izquierda), I2 (derecha) e I3 (superior); Ix = I1 − I2.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(12, math.radians(64))
    # fmt: off
    #              I1          I2         I3
    A = np.array([[28 - 15j,   -8,        15j],          # malla 1: 20 Ω, −j15 Ω, 8 Ω
                  [-8,         8 - 9j,    -16j],         # malla 2: 8 Ω, j16 Ω, −j25 Ω
                  [15j,        -16j,      10 + 1j]])     # malla 3: 10 Ω, j16 Ω, −j15 Ω
    # fmt: on
    I1, I2, I3 = np.linalg.solve(A, np.array([Vs, 0, 0]))
    Ix = I1 - I2
    return {
        'I1 [A]': I1,
        'I2 [A]': I2,
        'I3 [A]': I3,
        'Ix [A]': Ix,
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
