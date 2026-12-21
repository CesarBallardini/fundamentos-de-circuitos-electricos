"""Problema de práctica 3.11 (Alexander y Sadiku, 3.ª ed., sección 3.8, p. 107): una fuente de corriente controlada.

Circuito de la figura 3.36: nodo izquierdo L, con 2 Ω en serie con la fuente de 10 V (terminal + arriba) a tierra y
1 Ω a tierra (corriente i2 hacia abajo); fuente de 2 A de L al nodo derecho R; 4 Ω de L a R por arriba (corriente i1
hacia la derecha); en R, la fuente de corriente controlada i1 hacia tierra y 2 Ω a tierra (corriente i3 hacia abajo).

Planteo: la LCK en los nodos L y R, multiplicadas por 4 y por 2, con i1 = (vL − vR)/4.

Respuesta del libro: i1 = −0.4286 A, i2 = 2.286 A, i3 = 2 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vL  vR
    A = np.array([[7,  -1],   # nodo L: (vL − 10)/2 + vL + 2 + (vL − vR)/4 = 0, por 4
                  [0,  1]])   # nodo R: i1 + vR/2 = 2 + i1, por 2
    # fmt: on
    b = np.array([12, 4])
    vL, vR = np.linalg.solve(A, b)
    return {
        'i1 [A]': (vL - vR) / 4,
        'i2 [A]': vL / 1,
        'i3 [A]': vR / 2,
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
