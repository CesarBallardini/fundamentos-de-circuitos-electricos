"""Problema de práctica 3.7 (Alexander y Sadiku, 3.ª ed., sección 3.5, p. 100): un superlazo y un lazo más.

Circuito de la figura 3.25: lazo 1 con la fuente de 6 V (terminal + arriba) y, en la rama central, 2 Ω, la fuente
de 3 A (hacia abajo) y 1 Ω; lazo 2, abajo a la derecha, con la fuente de 3 A, el resistor de 1 Ω, 4 Ω arriba y
8 Ω a la derecha; lazo 3, arriba a la derecha, con el resistor de 2 Ω central, 2 Ω a la derecha y 4 Ω abajo.
Corrientes horarias.

Planteo: la fuente de 3 A, compartida por los lazos 1 y 2, da i1 − i2 = 3; LTK en el superlazo (sin la fuente ni el
resistor de 1 Ω en serie con ella) y en el lazo 3.

Respuesta del libro: i1 = 3.474 A, i2 = 0.4737 A, i3 = 1.1052 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3
    A = np.array([[1,  -1, 0],    # fuente de 3 A: i1 − i2 = 3
                  [2,  12, -6],   # superlazo: −6 + 2(i1 − i3) + 4(i2 − i3) + 8i2 = 0
                  [-2, -4, 8]])   # lazo 3: 2(i3 − i1) + 2i3 + 4(i3 − i2) = 0
    # fmt: on
    b = np.array([3, 6, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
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
