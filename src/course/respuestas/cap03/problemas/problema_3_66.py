"""Problema 3.66 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): cinco lazos con siete fuentes.

Figura 3.110, cinco lazos. Arriba, 10 Ω y 10 Ω; verticales superiores 8 Ω + 12 V, 4 Ω + 24 V y 8 Ω + 40 V (todas
con + arriba); fila media 6 Ω, 2 Ω, 2 Ω, 6 Ω; verticales inferiores 8 Ω + 30 V, 4 Ω, 4 Ω y 8 Ω + 32 V (+ arriba).
i1, i2 arriba; i3, i4, i5 abajo. LTK en los cinco lazos (ohms y volts); se escriben las ecuaciones y se resuelve el
sistema de 5 × 5.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1  i2  i3  i4  i5
    A = np.array([[30, -4, -6, -2, 0],    # lazo 1
                  [-4, 30, 0,  -2, -6],   # lazo 2
                  [-6, 0,  18, -4, 0],    # lazo 3
                  [-2, -2, -4, 12, -4],   # lazo 4
                  [0,  -6, 0,  -4, 18]])  # lazo 5
    # fmt: on
    b = np.array([-12, -16, 30, 0, -32])
    i1, i2, i3, i4, i5 = np.linalg.solve(A, b)
    return {
        'ecuaciones': (
            '30i1 − 4i2 − 6i3 − 2i4 = −12, −4i1 + 30i2 − 2i4 − 6i5 = −16, −6i1 + 18i3 − 4i4 = 30, −2i1 − 2i2 − '
            '4i3 + 12i4 − 4i5 = 0, −6i2 − 4i4 + 18i5 = −32'
        ),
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
