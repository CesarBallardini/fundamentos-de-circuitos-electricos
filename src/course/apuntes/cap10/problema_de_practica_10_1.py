"""Problema de práctica 10.1 (Alexander y Sadiku, 3.ª ed., sección 10.2, p. 416): análisis nodal en ca.

Figura 10.3, con ω = 2 rad/s: fuente de corriente de 10 sen 2t A que entra al nodo 1; del nodo 1 a tierra, 2 Ω (con
vx, + arriba); capacitor de 0.2 F del nodo 1 al nodo 2; bobina de 2 H del nodo 2 a tierra; 4 Ω del nodo 2 a la
fuente de tensión dependiente 3vx (+ arriba).

Planteo: 10 sen 2t = 10 cos(2t − 90°), fasor −j10 A; el capacitor es −j2.5 Ω y la bobina j4 Ω. Como vx = v1, la
fuente dependiente fija 3V1 en su borne y la rama de 4 Ω lleva (V2 − 3V1)/4 desde el nodo 2. Quedan dos ecuaciones
nodales en V1 y V2; las respuestas en seno tienen la fase del fasor más 90°.

Respuesta del libro: v1(t) = 11.32 sen(2t + 60.01°) V, v2(t) = 33.02 sen(2t + 57.12°) V.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 2.0  # rad/s
    Is = -10j  # 10 sen 2t A = 10∠−90° A
    yc = 1j * w * 0.2  # 0.2 F: −j2.5 Ω
    yl = 1 / (1j * w * 2)  # 2 H: j4 Ω
    # fmt: off
    #              V1                  V2
    A = np.array([[0.5 + yc,           -yc],                # nodo 1: entra Is
                  [-yc - 3 * 0.25,     yc + yl + 0.25]])    # nodo 2: (V2 − 3V1)/4 sale por el resistor de 4 Ω
    # fmt: on
    V1, V2 = np.linalg.solve(A, np.array([Is, 0]))
    return {
        'V1 [V]': complex(V1),
        'V2 [V]': complex(V2),
        'fase de v1 en seno [°]': math.degrees(cmath.phase(V1)) + 90,
        'fase de v2 en seno [°]': math.degrees(cmath.phase(V2)) + 90,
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
