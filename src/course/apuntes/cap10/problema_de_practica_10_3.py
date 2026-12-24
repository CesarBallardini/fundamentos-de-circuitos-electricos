"""Problema de práctica 10.3 (Alexander y Sadiku, 3.ª ed., sección 10.3, p. 418): análisis de lazo.

Figura 10.8 (dada con impedancias): lazo 1 a la izquierda (8 Ω, por el que baja Io; −j2 Ω arriba; j4 Ω en la rama
central), lazo 2 abajo a la derecha (j4 Ω, 6 Ω y la fuente de 10∠30° V, + arriba) y lazo 3 arriba (la fuente de
2∠0° A, con la flecha hacia la izquierda, y el resistor de 6 Ω).

Planteo: corrientes de lazo en sentido horario. La fuente de corriente está en el borde exterior del lazo 3 y apunta
contra su sentido: I3 = −2 A. I1 sube por el resistor de 8 Ω: Io = −I1. Comprobación: la ecuación del nodo M
(unión de −j2 Ω, j4 Ω y 6 Ω), con la rama 8 − j2 Ω a tierra, da Io = VM/(8 − j2).

Respuesta del libro: Io = 1.194∠65.45° A.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    E = cmath.rect(10, math.radians(30))
    I3 = -2.0
    # fmt: off
    #              I1         I2
    Z = np.array([[8 + 2j,    -4j],       # lazo 1: (8 − j2 + j4)I1 − j4·I2 = 0
                  [-4j,       6 + 4j]])   # lazo 2: −j4·I1 + (6 + j4)I2 − 6·I3 = −E
    # fmt: on
    I1, I2 = np.linalg.solve(Z, np.array([0, -E + 6 * I3]))
    # Comprobación nodal: entran 2 A al nodo M y salen por (8 − j2), j4 y 6 Ω hacia la fuente de tensión.
    VM = (2 + E / 6) / (1 / (8 - 2j) + 1 / 4j + 1 / 6)
    return {
        'I1 [A]': complex(I1),
        'I2 [A]': complex(I2),
        'Io [A]': complex(-I1),
        'Io por análisis nodal [A]': complex(VM / (8 - 2j)),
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
