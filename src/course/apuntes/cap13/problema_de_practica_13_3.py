"""Problema de práctica 13.3 (Alexander y Sadiku, 3.ª ed., sección 13.3, p. 567): energía en t = 1.5 s.

Figura 13.18: fuente de 20 cos 2t V, 4 Ω y 1/8 F en el lazo 1 con la bobina de 2 H (punto abajo); la de 1 H (punto
abajo) y 2 Ω en el lazo 2; M = 1 H. Con ω = 2 rad/s: j4 Ω, j2 Ω, jωM = j2 Ω y −j4 Ω. Corrientes de lazo horarias:
i1 baja por la bobina de 2 H y sale por su punto, i2 sube por la de 1 H y entra por el suyo: la mutua lleva signo
menos en las ecuaciones de lazo, 4 I1 − j2 I2 = 20 y −j2 I1 + (2 + j2) I2 = 0, y en la energía,
w = ½L1 i1² + ½L2 i2² − M i1 i2. Comprobación: la misma energía con las corrientes que entran por los puntos.

Respuesta del libro: k = 0.7071, w(1.5 s) = 9.85 J.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L1, L2, M, w = 2.0, 1.0, 1.0, 2.0  # H, H, H, rad/s
    C = 1 / 8  # F
    # fmt: off
    Z = np.array([[4 + 1 / (1j * w * C) + 1j * w * L1, -1j * w * M],
                  [-1j * w * M,                         2 + 1j * w * L2]])
    # fmt: on
    I1, I2 = (complex(x) for x in np.linalg.solve(Z, np.array([20, 0])))
    t = 1.5  # s
    i1 = (I1 * cmath.exp(1j * w * t)).real
    i2 = (I2 * cmath.exp(1j * w * t)).real
    iA, iB = -i1, i2  # corrientes que entran por los puntos
    return {
        'k': M / math.sqrt(L1 * L2),
        'I1 [A]': I1,
        'I2 [A]': I2,
        'i1(1.5 s) [A]': i1,
        'i2(1.5 s) [A]': i2,
        'w(1.5 s) [J]': 0.5 * L1 * i1**2 + 0.5 * L2 * i2**2 - M * i1 * i2,
        'w con las corrientes por los puntos [J]': 0.5 * L1 * iA**2 + 0.5 * L2 * iB**2 + M * iA * iB,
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
