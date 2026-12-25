"""Problema de práctica 13.2 (Alexander y Sadiku, 3.ª ed., sección 13.2, p. 563): una bobina en la rama común.

Figura 13.13: fuente de 12∠60° V, 5 Ω y la bobina de j2 Ω (punto a la izquierda) arriba del lazo 1; la bobina de
j6 Ω (punto abajo) en la rama común; el capacitor de −j4 Ω cierra el lazo 2; jωM = j3 Ω. Con IA = I1 entrando por
el punto de j2 e IB = I2 − I1 entrando por el de j6 (sube), VA = j2 IA + j3 IB y VB = j6 IB + j3 IA; las LTK dan
(5 + j2)I1 − j3 I2 = 12∠60° y −j3 I1 + j2 I2 = 0. Comprobación: potencia de la fuente igual a la del resistor.

Respuesta del libro: I1 = 2.15∠86.56° A, I2 = 3.23∠86.56° A.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    # fmt: off
    Z = np.array([[5 + 2j, -3j],    # lazo 1: 5 Ω, j2 Ω, j6 Ω y las dos mutuas
                  [-3j,     2j]])   # lazo 2: j6 Ω, −j4 Ω y la mutua
    # fmt: on
    Vs = cmath.rect(12, math.radians(60))
    I1, I2 = (complex(x) for x in np.linalg.solve(Z, np.array([Vs, 0])))
    return {
        'I1 [A]': I1,
        'I2 [A]': I2,
        'P fuente [W]': (Vs * I1.conjugate()).real,
        'P 5 Ω [W]': 5 * abs(I1) ** 2,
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
