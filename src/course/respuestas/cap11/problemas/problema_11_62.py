"""Problema 11.62 (Alexander y Sadiku, 3.ª ed., sección 11.7): tensión de la fuente de una línea con dos cargas.

Desde la fuente: una línea de 0.2 + j0.04 Ω, una carga de 10 W con fp 0.9 atrasado, otra línea de
0.3 + j0.15 Ω y una carga de 15 W con fp 0.8 adelantado, que tiene 120∠0° V rms. Se procede de la carga del extremo
hacia la fuente: I2 = (S2/V2)*, V1 = V2 + I2(0.3 + j0.15), I1 = (S1/V1)*, Vs = V1 + (I1 + I2)(0.2 + j0.04).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V2 = 120.0  # V rms, referencia
    S1 = complex(10, 10 * math.tan(math.acos(0.9)))  # atrasada
    S2 = complex(15, -15 * math.tan(math.acos(0.8)))  # adelantada
    I2 = (S2 / V2).conjugate()
    V1 = V2 + I2 * (0.3 + 0.15j)
    I1 = (S1 / V1).conjugate()
    return {'Vs rms [V]': V1 + (I1 + I2) * (0.2 + 0.04j)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
