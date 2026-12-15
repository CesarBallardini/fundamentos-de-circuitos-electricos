"""Problema 10.75 (Alexander y Sadiku, 3.ª ed., sección 10.7): pasaaltos de Sallen-Key de ganancia 3.

Figura 10.118: la fuente vs pasa por C1 = 1 nF hasta el nodo M y por C2 = 1 nF hasta el nodo P, que va a la entrada +
de un no inversor de ganancia 1 + R4/R3 = 1 + 40/20 = 3; de P a tierra, R2 = 100 kΩ; de M a la salida,
R1 = 100 kΩ. ω = 2000 rad/s.

Con Vs = 1 V y Vo = 3VP: nodo P, jωC2(VM − VP) = VP/R2; nodo M, jωC1(Vs − VM) = jωC2(VM − VP) + (VM − 3VP)/R1.
La ganancia es |Vo/Vs| y el desfase, el ángulo de Vo/Vs (en (−180°, 180°]).
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w = 2000.0  # rad/s
    R1 = R2 = 100e3
    YC1 = YC2 = 1j * w * 1e-9
    # fmt: off
    #              VM                       VP
    A = np.array([[YC2,                     -(YC2 + 1 / R2)],       # nodo P
                  [YC1 + YC2 + 1 / R1,      -YC2 - 3 / R1]])        # nodo M (Vo = 3VP)
    # fmt: on
    VM, VP = np.linalg.solve(A, np.array([0, YC1 * 1]))  # con Vs = 1 V
    g = 3 * VP
    desfase = math.degrees(cmath.phase(g))
    if desfase <= -180 + 1e-9:  # el ángulo en (−180°, 180°]
        desfase = 180.0
    return {
        'ganancia |Vo/Vs|': abs(g),
        'desfase [°]': desfase,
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
