"""Problema 3.67 (Alexander y Sadiku, 3.ª ed., sección 3.6): nodal por inspección con una fuente controlada.

Figura 3.111: nodos v1 (fuente controlada 3Vo que entra desde tierra y 10 Ω a tierra), v2 (5 Ω a tierra) y v3
(4 A que entran); 4 Ω de v1 a v2, 2 Ω de v2 a v3 (Vo = v2 − v3) y 2 A de v1 a v3 por arriba. G por inspección
(diagonal: suma de conductancias; fuera: menos la conductancia común) y la fuente controlada escrita como fuente;
después se reemplaza Vo y su término pasa a la izquierda.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1          v2               v3
    A = np.array([[1/10 + 1/4, -1/4 - 3,        3],     # nodo v1: entra 3Vo, sale 2 A
                  [-1/4,       1/4 + 1/5 + 1/2, -1/2],  # nodo v2
                  [0,          -1/2,            1/2]])  # nodo v3
    # fmt: on
    b = np.array([-2, 0, 2 + 4])
    v1, v2, v3 = np.linalg.solve(A, b)
    return {
        'ecuaciones': (
            '0.35v1 − 0.25v2 = 3Vo − 2, −0.25v1 + 0.95v2 − 0.5v3 = 0, −0.5v2 + 0.5v3 = 6, con Vo = v2 − v3'
        ),
        'Vo [V]': v2 - v3,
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
