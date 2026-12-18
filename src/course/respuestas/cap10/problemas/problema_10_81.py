"""Problema 10.81 (Alexander y Sadiku, 3.ª ed., sección 10.8): análisis nodal de un circuito con dos fuentes.

Figura 10.124: con ω = 1 rad/s: fuente de 24∠0° V de M a T (+ en T); fuente de 4∠0° A que entra en M; de M a Q
10 Ω; de T a R −j2 Ω; de R a Q 30 Ω; de Q a tierra j4 Ω; de R a S 25 Ω y de S a tierra 40 Ω, con Vo = VS.

El libro lo pide con PSpice; aquí, además del .ac de ngspice, análisis nodal con el supernodo T–M (VT = VM + 24)
y los nodos R, Q y S.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Y = 1 / (-2j)  # capacitor entre T y R
    # fmt: off
    #              VM            VR                         VQ                         VS
    A = np.array([[Y + 1 / 10,   -Y,                        -1 / 10,                   0],               # T–M
                  [-Y,           Y + 1 / 30 + 1 / 25,       -1 / 30,                   -1 / 25],         # R
                  [-1 / 10,      -1 / 30,                   1 / 10 + 1 / 30 + 1 / 4j,  0],               # Q
                  [0,            -1 / 25,                   0,                         1 / 25 + 1 / 40]])  # S
    # fmt: on
    b = np.array([4 - 24 * Y, 24 * Y, 0, 0])  # VT = VM + 24 pasa al lado derecho
    VM, VR, VQ, Vo = np.linalg.solve(A, b)
    return {
        'Vo [V]': Vo,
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
