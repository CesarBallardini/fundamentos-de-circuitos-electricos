"""Problema 11.7 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia del resistor de 10 Ω.

Fasores de pico. La fuente 8∠20° V hace circular Io por un resistor de 4 Ω hacia una fuente de tensión controlada
0.1Vo. A la derecha, la fuente de corriente controlada 8Io extrae corriente del nodo c, del que bajan j5 Ω y, por
−j5 Ω, el nodo d con el resistor de 10 Ω (Vo = Vd). Con Io = (8∠20° − 0.1Vd)/4, nodal en c y d.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(8, math.radians(20))  # V, pico
    ZL, ZC = 5j, 1 / (1j * 0.2)  # Ω: j5 y −j5
    # Incógnitas [Vc, Vd]; la fuente 8Io = 2(Vs − 0.1Vd) sale del nodo c.
    # fmt: off
    Y = np.array([
        [1 / ZL + 1 / ZC, -1 / ZC - 2 * 0.1],
        [-1 / ZC,          1 / ZC + 1 / 10],
    ])
    # fmt: on
    Vc, Vd = np.linalg.solve(Y, np.array([-2 * Vs, 0]))
    return {'P 10 Ω [W]': 0.5 * abs(Vd) ** 2 / 10}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
