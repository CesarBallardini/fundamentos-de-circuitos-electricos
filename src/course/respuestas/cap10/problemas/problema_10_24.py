"""Problema 10.24 (Alexander y Sadiku, 3.ª ed., sección 10.3): el circuito del problema 10.2 por mallas.

Es el circuito del problema 10.2 (figura 10.51): fuente de 4∠0° V, 2 Ω en serie y, en derivación,
−j5 Ω y j4 Ω. Malla 1: la fuente, 2 Ω y −j5 Ω; malla 2: −j5 Ω y j4 Ω, las dos en sentido horario.

Malla 1: (2 − j5)I1 + j5I2 = 4; malla 2: j5I1 − j1I2 = 0; Vo = j4·I2.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # fmt: off
    #              I1        I2
    A = np.array([[2 - 5j,   5j],         # malla 1
                  [5j,       -5j + 4j]])  # malla 2
    # fmt: on
    I1, I2 = np.linalg.solve(A, np.array([4, 0]))
    Vo = 4j * I2
    return {
        'I1 [A]': I1,
        'I2 [A]': I2,
        'Vo [V]': Vo,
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
