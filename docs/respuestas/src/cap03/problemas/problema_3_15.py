"""Problema 3.15 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): conductancias, un supernodo y potencias.

Figura 3.64, con conductancias en siemens: 6 S de L a tierra (io hacia abajo); 10 V (+ en L, − en M); 5 S de M a
tierra; 3 S de M a R; una fuente de 2 A de L a R; 4 A que entran a R. Supernodo L–M (vL − vM = 10) y LCK en R;
potencias, p = Gv².
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vL vM     vR
    A = np.array([[6, 5 + 3, -3],  # supernodo L–M: 6vL + 5vM + 3(vM − vR) + 2 = 0
                  [0, -3,    3],   # nodo R: 3(vR − vM) − 2 − 4 = 0
                  [1, -1,    0]])  # fuente: vL − vM = 10
    # fmt: on
    b = np.array([-2, 2 + 4, 10])
    vL, vM, vR = np.linalg.solve(A, b)
    return {
        'io [A]': 6 * vL,
        'p 6 S [W]': 6 * vL**2,
        'p 5 S [W]': 5 * vM**2,
        'p 3 S [W]': 3 * (vM - vR) ** 2,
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
