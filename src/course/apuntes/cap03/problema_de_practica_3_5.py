"""Problema de práctica 3.5 (Alexander y Sadiku, 3.ª ed., sección 3.4, p. 96): dos mallas con dos fuentes.

Circuito de la figura 3.19: malla 1 con la fuente de 12 V (terminal + arriba), 2 Ω arriba y 4 Ω abajo; malla 2 con
9 Ω arriba, la fuente de 8 V (terminal + arriba) a la derecha y 3 Ω abajo; 12 Ω en la rama común. Corrientes de
malla i1 e i2 en sentido horario.

Planteo: la LTK en cada malla, ordenada por incógnita y dividida por 6 y por 4.

Respuesta del libro: i1 = 2/3 A, i2 = 0 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2
    A = np.array([[3,  -2],   # malla 1: −12 + 2i1 + 12(i1 − i2) + 4i1 = 0, dividida por 6
                  [-3, 6]])   # malla 2: 9i2 + 8 + 3i2 + 12(i2 − i1) = 0, dividida por 4
    # fmt: on
    b = np.array([2, -2])
    i1, i2 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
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
