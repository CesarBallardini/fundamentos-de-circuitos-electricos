"""Problema 3.28 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): cuatro nodos con la referencia en el centro.

Figura 3.77, con la referencia en el nodo central: 10 Ω de c a d; 5 Ω de c a tierra; 4 Ω de c a b; 20 Ω de d y
8 Ω de b a tierra; 16 Ω de a a tierra; de d baja 4 Ω hasta P y una fuente de 30 V (+ abajo, en a), así que
vP = va − 30; de b baja 8 Ω hasta Q y una fuente de 45 V (+ arriba, − en a), así que vQ = va + 45. Cada fuente
queda en serie con su resistor: LCK en a, b, c y d.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              va                vb               vc                vd
    A = np.array([[1/16 + 1/4 + 1/8, -1/8,            0,                -1/4],                # nodo a
                  [-1/8,             1/4 + 1/8 + 1/8, -1/4,             0],                   # nodo b
                  [0,                -1/4,            1/10 + 1/5 + 1/4, -1/10],               # nodo c
                  [-1/4,             0,               -1/10,            1/10 + 1/20 + 1/4]])  # nodo d
    # fmt: on
    b = np.array([30 / 4 - 45 / 8, 45 / 8, 0, -30 / 4])
    va, vb, vc, vd = np.linalg.solve(A, b)
    return {
        'va [V]': va,
        'vb [V]': vb,
        'vc [V]': vc,
        'vd [V]': vd,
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
