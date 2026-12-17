"""Problema 3.80 (Alexander y Sadiku, 3.ª ed., sección 3.8): cuatro nodos con una fuente controlada.

Figura 3.120: 8 A de v4 a v1; 10 Ω de v1 a v2; 12 Ω de v2 a v3; 4 Ω de v2 a tierra; 2 Ω (Io, de tierra hacia v4) y
1 Ω de v4 a tierra; 20 V (+ en v3); fuente controlada 6Io (+ en v2, − en v3) por arriba. En la netlist, 6Io =
6(−v4/2) es una E de ganancia −3 controlada por v4. v3 = 20 V; la fuente controlada fija v2; la LCK en v1 y en v4 da
las otras dos.

El enunciado pide PSpice; aquí, ngspice: la netlist es la pestaña SPICE, y Python y Octave resuelven el mismo
circuito por análisis nodal.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    v3 = 20  # fuente de 20 V
    # fmt: off
    #              v1    v2     v4
    A = np.array([[1/10, -1/10, 0],         # nodo v1: entran 8 A
                  [0,    1,     3],         # fuente controlada: v2 − v3 = 6Io = −3v4
                  [0,    0,     1/2 + 1]])  # nodo v4: salen 8 A
    # fmt: on
    b = np.array([8, v3, -8])
    v1, v2, v4 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
        'v4 [V]': v4,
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
