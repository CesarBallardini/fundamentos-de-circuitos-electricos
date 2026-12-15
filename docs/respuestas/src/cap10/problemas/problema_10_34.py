"""Problema 10.34 (Alexander y Sadiku, 3.ª ed., sección 10.3): el circuito del ejemplo 10.10 por mallas.

Es el circuito del ejemplo 10.10 (figura 10.28): fuente de 40∠90° V, 5 Ω, la rama de 8 − j2 Ω, la
fuente de 3∠0° A, la rama de 10 + j4 Ω y la carga de 20 + j15 Ω, por la que baja Io.

Malla 1: (8 − j2)(I1 − I2) + (10 + j4)(I1 − I3) = j40; supermalla 2–3, alrededor de la fuente de corriente:
5I2 + (8 − j2)(I2 − I1) + (10 + j4)(I3 − I1) + (20 + j15)I3 = 0; restricción I3 − I2 = 3; Io = I3.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Za, Zb, Zc = 8 - 2j, 10 + 4j, 20 + 15j
    # fmt: off
    #              I1             I2         I3
    A = np.array([[Za + Zb,       -Za,       -Zb],         # malla 1
                  [-(Za + Zb),    5 + Za,    Zb + Zc],     # supermalla 2–3
                  [0,             -1,        1]])          # I3 − I2 = 3
    # fmt: on
    I1, I2, Io = np.linalg.solve(A, np.array([40j, 0, 3]))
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
