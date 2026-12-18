"""Problema 10.35 (Alexander y Sadiku, 3.ª ed., sección 10.3): el problema de práctica 10.10 por mallas.

Es el circuito de la figura 10.30 (problema de práctica 10.10): fuente de 20∠0° V, la rama de
4 + j2 Ω, 8 Ω, la fuente de 4∠−90° A, la rama de 1 − j3 Ω y la carga de 10 − j5 Ω, por la que circula Io.

Malla superior: (4 + j2)I1 + (1 − j3)(I1 − I3) + 8(I1 − I2) = 0; supermalla: 8(I2 − I1) + (1 − j3)(I3 − I1) +
(10 − j5)I3 = 20; restricción I3 − I2 = −j4; Io = I3.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Za, Zb, Zd = 4 + 2j, 1 - 3j, 10 - 5j
    # fmt: off
    #              I1              I2      I3
    A = np.array([[Za + Zb + 8,    -8,     -Zb],          # malla superior
                  [-(8 + Zb),      8,      Zb + Zd],      # supermalla
                  [0,              -1,     1]])           # I3 − I2 = 4∠−90°
    # fmt: on
    I1, I2, Io = np.linalg.solve(A, np.array([0, 20, -4j]))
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
