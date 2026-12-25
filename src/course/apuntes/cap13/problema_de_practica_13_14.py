"""Problema de práctica 13.14 (Alexander y Sadiku, 3.ª ed., sección 13.8, p. 591): un ideal 2:3 entre dos ramas.

Figura 13.58: la fuente de 100∠20° V (nodo A) alimenta por 20 Ω y j15 Ω en serie el nodo C, y por 10 Ω el borne
con punto (P) del primario de un ideal 2:3; el secundario tiene el punto abajo, en la línea común, y su borne
superior S pasa por 30 Ω a C; de C baja −j16 Ω. Ideal: V2 = −(3/2) V1 (V2 con el + en el terminal sin punto), y la
corriente I1 que entra por P y la que sale por S, IS, cumplen IS = −(2/3) I1. Nodos P y C con I1 como incógnita.
Comprobación: la potencia compleja de la fuente es la de los elementos, y el transformador no absorbe.

Respuesta del libro: V1 = 63.1∠28.65° V, V2 = 94.64∠−151.4° V.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, n = cmath.rect(100, math.radians(20)), 1.5
    Zs, Zc = 20 + 15j, -16j
    # Incógnitas: V1 (= VP), VC, I1; VS = −n V1, la corriente que sale por S es −I1/n.
    # fmt: off
    A = np.array([
        [1 / 10, 0,                         1],      # nodo P: (Vs − V1)/10 = I1
        [-n / 30, -1 / 30,                  1 / n],  # borne S: (VS − VC)/30 = −I1/n
        [n / 30, 1 / Zs + 1 / 30 + 1 / Zc,  0],      # nodo C: (VC − Vs)/Zs + (VC − VS)/30 + VC/Zc = 0
    ], complex)
    # fmt: on
    b = np.array([Vs / 10, 0, Vs / Zs])
    V1, VC, I1 = (complex(x) for x in np.linalg.solve(A, b))
    V2 = -n * V1
    IS = -I1 / n
    S = Vs * (((Vs - V1) / 10) + (Vs - VC) / Zs).conjugate()
    absorbida = (
        10 * abs((Vs - V1) / 10) ** 2 + Zs * abs((Vs - VC) / Zs) ** 2 + 30 * abs(IS) ** 2 + Zc * abs(VC / Zc) ** 2
    )
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
        'VC [V]': VC,
        'S fuente [VA]': S,
        'S absorbida por los elementos [VA]': absorbida,
        'S primario [VA]': V1 * I1.conjugate(),
        'S secundario, entregada [VA]': V2 * IS.conjugate(),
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
