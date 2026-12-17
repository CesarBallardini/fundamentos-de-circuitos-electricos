"""Ejemplo 3.6 (Alexander y Sadiku, 3.ª ed., sección 3.4, pp. 96–97): tres lazos con una fuente controlada.

Circuito de la figura 3.20: fuente de 24 V a la izquierda; desde el nodo superior A bajan 10 Ω (corriente Io) y,
por la derecha, 24 Ω; debajo del de 10 Ω, 12 Ω hasta la línea inferior; 4 Ω une el punto entre 10 Ω y 12 Ω con el
pie del de 24 Ω, del que baja la fuente controlada 4Io (+ arriba). Lazos i1, i2, i3 horarios.

Planteo: la LTK en los tres lazos con Io = i1 − i2, divididas como en el libro (ecuaciones 3.6.1 a 3.6.3):
22i1 − 10i2 − 12i3 = 24, −10i1 + 38i2 − 4i3 = 0 y 4(i1 − i2) + 12(i3 − i1) + 4(i3 − i2) = 0.

Respuesta del libro: i1 = 2.25 A, i2 = 0.75 A, i3 = 1.5 A, Io = 1.5 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3
    A = np.array([[11, -5, -6],  # lazo 1, entre 2
                  [-5, 19, -2],  # lazo 2, entre 2
                  [-1, -1, 2]])  # lazo 3, entre 8
    # fmt: on
    b = np.array([12, 0, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'Io [A]': i1 - i2,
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
