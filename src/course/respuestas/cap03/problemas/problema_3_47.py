"""Problema 3.47 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.19 por lazos.

El circuito del problema 3.19 (figura 3.68) por análisis de lazo. Lazos horarios: iA = 5 A (entre la fuente de 5 A
y el 4 Ω), iB = 3 A (entre la fuente de 3 A y el 2 Ω), iC entre el 2 Ω superior y los 8 Ω–4 Ω, iD con 4 Ω, 8 Ω
y 2 Ω, iE con 2 Ω, 4 Ω, 8 Ω y 12 V. Las dos fuentes de corriente fijan iA e iB; LTK en iC, iD e iE; las tensiones,
por la ley de Ohm.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              iC  iD  iE
    A = np.array([[14, -8, -4],   # lazo C
                  [-8, 14, -2],   # lazo D
                  [-4, -2, 14]])  # lazo E
    # fmt: on
    b = np.array([6, 20, -12])
    iC, iD, iE = np.linalg.solve(A, b)
    return {
        'v1 [V]': 4 * (5 - iD),
        'v2 [V]': 2 * (iD - iE),
        'v3 [V]': 12 + 8 * iE,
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
