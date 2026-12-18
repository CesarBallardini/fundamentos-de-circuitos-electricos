"""Problema 3.55 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un rectángulo con diagonales, por nodos.

Figura 3.100: un rectángulo con esquinas TL, TR, BL y BR (tierra) y las dos diagonales unidas en el centro X (el
cruce se toma como nodo). Lados: 10 V (+ en TL, − en TR) arriba, 4 A de BL a TL a la izquierda, 2 Ω a la derecha,
8 V (+ en BL, − en BR) abajo. Diagonales desde X: 6 Ω a TL (I1, de X a TL), 12 Ω a BL (I2, de X a BL), 4 Ω a BR
(I3) y una fuente de 1 A de TR a X. Por nodos, más corto que por lazos: vBL = 8 V, supernodo TL–TR
(vTL − vTR = 10) y LCK en X. I2 da cero: se redondea a 12 decimales.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    vBL = 8  # fuente de 8 V
    # fmt: off
    #              vTL   vTR  vX
    A = np.array([[1/6,  1/2, -1/6],              # supernodo TL–TR: entran 4 A, salen 1 A
                  [-1/6, 0,   1/6 + 1/12 + 1/4],  # nodo X: entra 1 A
                  [1,    -1,  0]])                # fuente de 10 V: vTL − vTR = 10
    # fmt: on
    b = np.array([4 - 1, 1 + vBL / 12, 10])
    vTL, vTR, vX = np.linalg.solve(A, b)
    return {
        'I1 [A]': (vX - vTL) / 6,
        'I2 [A]': round((vX - vBL) / 12, 12) + 0.0,
        'I3 [A]': vX / 4,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
