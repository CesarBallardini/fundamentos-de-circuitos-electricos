"""Problema de práctica 10.2 (Alexander y Sadiku, 3.ª ed., sección 10.2, p. 417): un supernodo.

Figura 10.6 (dada con impedancias): fuente de 15∠0° V (+ arriba) y 4 Ω hasta el nodo 1; j4 Ω del nodo 1 a tierra;
fuente de 20∠60° V entre los nodos 1 (+) y 2; del nodo 2 a tierra, −j1 Ω y 2 Ω.

Planteo: la fuente de 20∠60° V une dos nodos que no son la referencia: supernodo. LCK del supernodo y ecuación de
la fuente, V1 − V2 = 20∠60°.

Respuesta del libro: V1 = 19.36∠69.67° V, V2 = 3.376∠165.7° V.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    E = cmath.rect(20, math.radians(60))
    # fmt: off
    #              V1                 V2
    A = np.array([[1 / 4 + 1 / 4j,    1 / -1j + 1 / 2],   # supernodo: (V1 − 15)/4 + V1/j4 + V2/(−j1) + V2/2 = 0
                  [1,                 -1]])                # fuente: V1 − V2 = 20∠60°
    # fmt: on
    V1, V2 = np.linalg.solve(A, np.array([15 / 4, E]))
    return {'V1 [V]': complex(V1), 'V2 [V]': complex(V2)}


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
