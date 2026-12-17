"""Ejemplo 3.11 (Alexander y Sadiku, 3.ª ed., sección 3.8, pp. 106–107): fuente de tensión controlada por tensión.

Circuito de las figuras 3.34 y 3.35: fuente de 24 V (nodo s), R1 = 4 Ω entre s y el nodo a, R2 = 2 Ω de a a
tierra (corriente i1 hacia abajo), R6 = 1 Ω entre a y el nodo b, R5 = 2 Ω entre a y el nodo x, la fuente
controlada E1 = 3vo entre x (−) y b (+), R3 = 8 Ω de b a tierra (i2) y R4 = 4 Ω de b a tierra (i3, tensión vo).

Planteo MNA: incógnitas vs, va, vx, vb, la corriente iV de la fuente de 24 V y la corriente iE de E1 (ambas de
+ a −, por dentro). La fuente controlada agrega la fila vb − vx − 3vb = 0, que hace no simétrica la matriz.
La suma de las potencias absorbidas es cero.

Respuesta del libro: i1 = i2 = 1.333 A, i3 = 2.67 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vs    va                   vx    vb             iV iE
    A = np.array([[1/4,  -1/4,                0,    0,             1, 0],   # nodo s
                  [-1/4, 1/4 + 1/2 + 1 + 1/2, -1/2, -1,            0, 0],   # nodo a
                  [0,    -1/2,                1/2,  0,             0, -1],  # nodo x
                  [0,    -1,                  0,    1 + 1/8 + 1/4, 0, 1],   # nodo b
                  [1,    0,                   0,    0,             0, 0],   # fuente: vs = 24
                  [0,    0,                   -1,   1 - 3,         0, 0]])  # E1: vb − vx = 3vo, vo = vb
    # fmt: on
    b = np.array([0, 0, 0, 0, 24, 0])
    vs, va, vx, vb, iV, iE = np.linalg.solve(A, b)
    P = [
        (vs - va) ** 2 / 4,
        va**2 / 2,
        (va - vb) ** 2 / 1,
        (va - vx) ** 2 / 2,
        vb**2 / 8,
        vb**2 / 4,
        vs * iV,
        (vb - vx) * iE,
    ]  # R1 a R6, V 24 V, E1
    suma = round(sum(P), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    return {
        'i1 [A]': va / 2,
        'i2 [A]': vb / 8,
        'i3 [A]': vb / 4,
        'suma de potencias absorbidas [W]': suma,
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
