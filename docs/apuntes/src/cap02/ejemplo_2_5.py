"""Ejemplo 2.5 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 40): LTK en un lazo.

Figura 2.21: una fuente de 20 V (+ arriba), un resistor de 2 Ω arriba con v1 (+ a la izquierda) y uno de 3 Ω a la
derecha con v2 (− arriba, + abajo). Incógnitas: la corriente i (horaria), v1 y v2. Filas: la LTK del lazo,
−20 + v1 − v2 = 0, y la ley de Ohm de cada resistor con su polaridad, v1 = 2i y v2 = −3i.

Respuesta del libro: i = 4 A, v1 = 8 V, v2 = −12 V.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema A·x = b con x = [i, v1, v2] y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i     v1    v2
    A = np.array([[0.0,  1.0, -1.0],   # LTK: v1 − v2 = 20
                  [-2.0, 1.0,  0.0],   # Ohm: v1 = 2i
                  [3.0,  0.0,  1.0]])  # Ohm: v2 = −3i (i entra a 3 Ω por su −)
    # fmt: on
    b = np.array([20.0, 0.0, 0.0])
    i, v1, v2 = linalg.solve(A, b)
    return {'i [A]': i, 'v1 [V]': v1, 'v2 [V]': v2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
