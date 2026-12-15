"""Ejemplo 13.9 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 579): un transformador ideal que no se puede reflejar.

Figura 13.39: 120∠0° V (eficaz), 20 Ω e ideal 2:1 (n = 1/2; punto del primario arriba, del secundario
abajo); los bornes inferiores de los dos devanados van a tierra por 30 Ω, y el secundario alimenta 10 Ω. Incógnitas
I1, I2 (lazos horarios), V1 y V2 (+ arriba). Filas: las dos LTK, V2 = −V1/2 e I2 = −2I1 (las dos corrientes
entran por los puntos).

Respuesta del libro: I2 = −0.7272 A y P = 5.3 W en el resistor de 10 Ω.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    # fmt: off
    #              I1     I2     V1    V2
    A = np.array([[50.0, -30.0,  1.0,  0.0],   # LTK lazo 1: 20I1 + V1 + 30(I1 − I2) = 120
                  [-30.0, 40.0,  0.0, -1.0],   # LTK lazo 2: −V2 + 10I2 + 30(I2 − I1) = 0
                  [0.0,   0.0,   0.5,  1.0],   # V2 = −V1/2
                  [2.0,   1.0,   0.0,  0.0]])  # I2 = −2I1
    # fmt: on
    I1, I2, V1, V2 = np.linalg.solve(A, np.array([120.0, 0.0, 0.0, 0.0]))
    return {'I2 [A]': I2, 'P 10 Ω [W]': I2**2 * 10}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
