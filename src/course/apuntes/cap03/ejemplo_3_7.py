"""Ejemplo 3.7 (Alexander y Sadiku, 3.ª ed., sección 3.5, pp. 99–100): superlazo con una fuente controlada.

Circuito de la figura 3.24: cuatro lazos horarios. Fuente de 5 A de P hacia la derecha, entre los lazos 1 y 2;
fuente controlada 3Io hacia abajo, hasta Q, entre los lazos 2 y 3; 2 Ω arriba (lazo 1), 6 Ω a la izquierda
(lazo 2), 4 Ω (lazo 3), 8 Ω entre los lazos 3 y 4, 2 Ω arriba del lazo 4 y una fuente de 10 V (+ arriba) a la
derecha, con Io hacia arriba, así que Io = −i4.

Planteo del libro: LTK en el superlazo que forman los lazos 1, 2 y 3; LCK en P (i2 = i1 + 5) y en Q
(i2 = i3 − 3i4); LTK en el lazo 4.

Respuesta del libro: i1 = −7.5 A, i2 = −2.5 A, i3 = 3.93 A, i4 = 2.143 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2 i3     i4
    A = np.array([[2,  6, 4 + 8, -8],      # superlazo: 2i1 + 4i3 + 8(i3 − i4) + 6i2 = 0
                  [-1, 1, 0,     0],       # nodo P: i2 = i1 + 5
                  [0,  1, -1,    3],       # nodo Q: i2 = i3 + 3Io, Io = −i4
                  [0,  0, -8,    2 + 8]])  # lazo 4: 2i4 + 8(i4 − i3) + 10 = 0
    # fmt: on
    b = np.array([0, 5, 0, -10])
    i1, i2, i3, i4 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'i4 [A]': i4,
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
