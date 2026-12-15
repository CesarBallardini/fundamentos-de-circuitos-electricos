"""Problema 10.27 (Alexander y Sadiku, 3.ª ed., sección 10.3): corrientes de malla con dos fuentes.

Figura 10.75: fuente de 40∠30° V con j10 Ω en serie hasta el nodo A; de A a tierra −j20 Ω; de A a B un resistor
de 40 Ω, y en B una fuente de 50∠0° V. Mallas I1 (izquierda) e I2 (derecha), en sentido horario.

Malla 1: −j10I1 + j20I2 = 40∠30°; malla 2: j20I1 + (40 − j20)I2 = −50.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V1 = cmath.rect(40, math.radians(30))
    # fmt: off
    #              I1          I2
    A = np.array([[10j - 20j,  20j],          # malla 1
                  [20j,        40 - 20j]])    # malla 2
    # fmt: on
    I1, I2 = np.linalg.solve(A, np.array([V1, -50]))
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
