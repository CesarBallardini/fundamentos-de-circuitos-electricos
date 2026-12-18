"""Problema 3.26 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres nodos con fuentes en serie con resistores.

Figura 3.75: 3 A de v1 a v3 y 10 Ω de v1 a v3 (io, de v1 a v3); 5 Ω de v1 a v2 y de v2 a v3; ramas a tierra: 20 Ω
y 15 V (+ arriba) desde v1, 5 Ω y la fuente controlada 4io (+ arriba) desde v2, 15 Ω y 10 V (− arriba) desde v3.
LCK en los tres nodos con io = (v1 − v3)/10, así que la fuente controlada vale 0.4(v1 − v3).
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1                 v2               v3
    A = np.array([[1/10 + 1/5 + 1/20, -1/5,            -1/10],               # nodo v1
                  [-1/5 - 0.4/5,      1/5 + 1/5 + 1/5, -1/5 + 0.4/5],        # nodo v2: rama (v2 − 4io)/5
                  [-1/10,             -1/5,            1/10 + 1/5 + 1/15]])  # nodo v3
    # fmt: on
    b = np.array([15 / 20 - 3, 0, 3 - 10 / 15])
    v1, v2, v3 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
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
