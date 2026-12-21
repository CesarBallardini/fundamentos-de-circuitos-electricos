"""Problema de práctica 3.6 (Alexander y Sadiku, 3.ª ed., sección 3.4, p. 98): tres lazos y una fuente controlada.

Circuito de la figura 3.21: lazo 1 con la fuente de 20 V (terminal + arriba), 4 Ω arriba y 2 Ω a la derecha; lazo 2
con 2 Ω, 8 Ω arriba y la fuente de tensión controlada 10Io a la derecha (terminal − arriba); lazo 3, arriba, con
6 Ω, 8 Ω y 4 Ω. Io sube por el lado izquierdo del lazo 3, así que Io = i3. Corrientes horarias.

Planteo: la LTK en los tres lazos, con la tensión de la fuente controlada escrita como 10·i3.

Respuesta del libro: Io = −5 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3
    A = np.array([[6,  -2, -4],    # lazo 1: −20 + 4(i1 − i3) + 2(i1 − i2) = 0
                  [-2, 10, -18],   # lazo 2: 2(i2 − i1) + 8(i2 − i3) − 10i3 = 0
                  [-4, -8, 18]])   # lazo 3: 6i3 + 8(i3 − i2) + 4(i3 − i1) = 0
    # fmt: on
    b = np.array([20, 0, 0])
    i1, i2, i3 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'Io [A]': i3,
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
