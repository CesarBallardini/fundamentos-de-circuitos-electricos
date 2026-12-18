"""Ejemplo 10.13 (Alexander y Sadiku, 3.ª ed., sección 10.8, pp. 433–434): análisis de ca con una fuente dependiente.

Circuito de la figura 10.35: fuente de 8 sen(1000t + 50°) V = 8∠−40° V; 4 kΩ hasta el nodo A; de A a
tierra un capacitor de 2 µF, por el que baja io; de A al nodo de salida O un inductor de 50 mH; en O entra una
fuente dependiente 0.5io, y de O a tierra hay 2 kΩ, con la tensión vo.

El libro lo resuelve con PSpice a f = 159.155 Hz (ω = 1000 rad/s): el capacitor es −j500 Ω y el inductor j50 Ω.
Aquí, dos ecuaciones nodales, en A y en O.

Respuesta del libro: Vo = 1.55∠−95.18° V, Io = 3.264∠−37.43° mA (errata: 3.264∠−3.74° mA; el listado
imprime −3.743E+01 por −3.743E+00).
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 1000.0  # rad/s
    Vs = cmath.rect(8, math.radians(-40))  # 8 sen(1000t + 50°) = 8 cos(1000t − 40°)
    YC = 1j * w * 2e-6  # −j500 Ω
    YL = 1 / (1j * w * 50e-3)  # j50 Ω
    # fmt: off
    #              VA                    VO
    A = np.array([[1 / 4e3 + YC + YL,    -YL],              # nodo A
                  [-YL - 0.5 * YC,       YL + 1 / 2e3]])    # nodo O (entra 0.5·io = 0.5·YC·VA)
    # fmt: on
    VA, Vo = np.linalg.solve(A, np.array([Vs / 4e3, 0]))
    Io_mA = YC * VA * 1e3
    return {
        'Vo [V]': Vo,
        'Io [mA]': Io_mA,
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
