"""Problema 10.33 (Alexander y Sadiku, 3.ª ed., sección 10.3): el circuito del problema 10.15 por mallas.

Es el circuito del problema 10.15 (figura 10.64), ahora por mallas: la malla 1 tiene la fuente de
20∠−90° V, 2 Ω y −j2 Ω; la 2, la fuente de 5∠0° A sobre j1 Ω, que la fija en I2 = 5 A; las mallas 3 y 4 tienen
entre ellas la fuente controlada 2I y forman una supermalla.

Malla 1: 2I1 − j2(I1 − I3) = 20∠−90°; supermalla 3–4: −j2(I3 − I1) + j(I3 − 5) + 4I4 = 0; restricción
I4 − I3 = 2I, con I = I1 − I3 la corriente del capacitor.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I2 = 5.0  # la fuente de corriente fija la malla 2
    # fmt: off
    #              I1        I3          I4
    A = np.array([[2 - 2j,   2j,         0],     # malla 1
                  [2j,       -2j + 1j,   4],     # supermalla 3–4
                  [-2,       1,          1]])    # I4 − I3 = 2(I1 − I3)
    # fmt: on
    I1, I3, I4 = np.linalg.solve(A, np.array([-20j, 1j * I2, 0]))
    I_C = I1 - I3  # la corriente I del capacitor
    return {
        'I [A]': I_C,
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
