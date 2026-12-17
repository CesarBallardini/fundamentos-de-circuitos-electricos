"""Problema 3.10 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres nodos con una fuente controlada.

Figura 3.59: nodos L, M y R. 1 Ω de L a R; 4 A de L a M; fuente controlada 2Io de M a R; 8 Ω de L a tierra (Io
hacia abajo, Io = vL/8), 2 Ω de M y 4 Ω de R a tierra. LCK en los tres nodos (corrientes que salen = 0), con el
término de la fuente controlada pasado al lado izquierdo.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vL        vM   vR
    A = np.array([[1 + 1/8,  0,   -1],        # nodo L: (vL − vR)/1 + 4 + vL/8 = 0
                  [2/8,      1/2, 0],         # nodo M: −4 + 2Io + vM/2 = 0
                  [-1 - 2/8, 0,   1 + 1/4]])  # nodo R: (vR − vL)/1 − 2Io + vR/4 = 0
    # fmt: on
    b = np.array([-4, 4, 0])
    vL, vM, vR = np.linalg.solve(A, b)
    return {
        'Io [A]': vL / 8,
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
