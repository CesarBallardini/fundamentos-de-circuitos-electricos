"""Problema 10.38 (Alexander y Sadiku, 3.ª ed., sección 10.3): mallas, supermalla y fuente de tensión flotante.

Figura 10.83: la fuente de 10∠90° V (+ en T) une T con R; la de 2∠0° A va de P a T y fija la malla 1 en I1 = 2 A;
de T a C 2 Ω, de P a C j2 Ω, de C a R −j4 Ω; de P y de R a tierra, 1 Ω cada uno, y la fuente de 4∠0° A que
entra en C separa las mallas 3 y 4, que forman una supermalla. Io es la corriente del cable superior que sale
del + de la fuente de tensión hacia la izquierda.

Malla 2: 2(I2 − 2) + j10 − j4(I2 − I4) = 0; supermalla 3–4: j2(I3 − 2) + I3 − j4(I4 − I2) + I4 = 0;
I4 − I3 = 4; Io = −I2.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I1 = 2.0  # la fuente de 2 A fija la malla 1
    Vs = 10j  # 10∠90° V
    # fmt: off
    #              I2         I3         I4
    A = np.array([[2 - 4j,    0,         4j],          # malla 2
                  [4j,        1 + 2j,    1 - 4j],      # supermalla 3–4
                  [0,         -1,        1]])          # I4 − I3 = 4
    # fmt: on
    I2, I3, I4 = np.linalg.solve(A, np.array([2 * I1 - Vs, 2j * I1, 4]))
    Io = -I2
    return {
        'Io [A]': Io,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
