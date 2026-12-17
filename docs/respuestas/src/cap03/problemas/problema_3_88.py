"""Problema 3.88 (Alexander y Sadiku, 3.ª ed., sección 3.9): ganancia con realimentación.

Figura 3.124: vs, 200 Ω hasta A; 100 Ω de A a tierra; 2 kΩ de A a B (Io); fuente controlada vo/1000 (+ en B); a la
salida, 40Io que sale del nodo vo hacia tierra y 10 kΩ. Con vs = 1 V: LCK en A, Io = (vA − vo/1000)/2k y
vo = −40Io · 10k.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    vs = 1  # V
    # fmt: off
    #              vA             vo       Io
    A = np.array([[1/200 + 1/100, 0,       1],         # nodo A
                  [1,             -1/1000, -2e3],      # Io = (vA − vo/1000)/2k
                  [0,             1,       40*10e3]])  # salida: vo = −40 Io · 10k
    # fmt: on
    b = np.array([vs / 200, 0, 0])
    vA, vo, Io = np.linalg.solve(A, b)
    return {
        'vo/vs': vo / vs,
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
