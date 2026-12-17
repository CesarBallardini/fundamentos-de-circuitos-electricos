"""Problema 3.64 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un supernodo con dos fuentes controladas.

Figura 3.108: 100 V (+ en S) y 50 Ω hasta A; 10 Ω de A a B (vo = vA − vB); 10 Ω de A al nodo M (io hacia abajo,
io = (vA − vM)/10); fuente controlada 4io (+ en B, − en M); 40 Ω de B a tierra; de M salen 0.2vo hacia tierra y
entran 2 A. LCK en A y en el supernodo B–M, más la restricción vB − vM = 4io.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vA                  vB                 vM
    A = np.array([[1/50 + 1/10 + 1/10, -1/10,             -1/10],      # nodo A
                  [-1/10 - 1/10 + 0.2, 1/10 + 1/40 - 0.2, 1/10],       # supernodo B–M: sale 0.2vo, entran 2 A
                  [-0.4,               1,                 -1 + 0.4]])  # fuente controlada: vB − vM = 4(vA − vM)/10
    # fmt: on
    b = np.array([100 / 50, 2, 0])
    vA, vB, vM = np.linalg.solve(A, b)
    return {
        'vo [V]': vA - vB,
        'io [A]': (vA - vM) / 10,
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
