"""Ejemplo 3.9 (Alexander y Sadiku, 3.ª ed., sección 3.6, pp. 103–104): la matriz de resistencias por inspección.

Circuito de la figura 3.29: cinco lazos horarios. Lazo 1 arriba, con 5 Ω; fila media con 2 Ω, una fuente de 4 V
(+ a la izquierda) y otros 2 Ω; rama izquierda con 2 Ω y 10 V (+ arriba); 4 Ω vertical entre los lazos 2 y 3; rama
derecha con 3 Ω y 12 V (+ arriba); abajo, los lazos 4 y 5 con 1 Ω y 1 Ω (arriba), 4 Ω y 3 Ω (verticales) y una
fuente de 6 V (+ arriba) entre los lazos 5 y 3.

Planteo por inspección, R·i = v (ohms y volts): en la diagonal, la resistencia total de cada lazo; fuera, menos la
compartida; a la derecha, la subida neta de tensión de las fuentes al recorrer el lazo. El libro deja el sistema
planteado; aquí se resuelve.

Respuesta del libro: sólo el sistema; resolviéndolo, i1 = 0.3829 A, i2 = 0.2110 A, i3 = −0.4878 A,
i4 = −0.7184 A, i5 = −1.986 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1         i2                 i3         i4         i5
    A = np.array([[5 + 2 + 2, -2,                -2,        0,         0],       # lazo 1
                  [-2,        2 + 4 + 1 + 1 + 2, -4,        -1,        -1],      # lazo 2
                  [-2,        -4,                2 + 3 + 4, 0,         0],       # lazo 3
                  [0,         -1,                0,         1 + 3 + 4, -3],      # lazo 4
                  [0,         -1,                0,         -3,        3 + 1]])  # lazo 5
    # fmt: on
    b = np.array([4, 10 - 4, 6 - 12, 0, -6])
    i1, i2, i3, i4, i5 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'i4 [A]': i4,
        'i5 [A]': i5,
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
