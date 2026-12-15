"""Problema 10.82 (Alexander y Sadiku, 3.ª ed., sección 10.8): el circuito del problema 10.19 con el simulador.

Es el circuito del problema 10.19 (figura 10.68): fuente de 12∠0° V entre L (+) y M; de L a R j2 Ω;
de M a R 4 Ω; de L a tierra 2 Ω (tensión Vo); de M a tierra −j4 Ω, y una fuente controlada 0.2Vo que entra en R.

El libro lo pide con PSpice: el .cir lo simula con ω = 1 rad/s (j2 Ω → 2 H, −j4 Ω → 0.25 F); el programa
repite el análisis nodal del 10.19 (supernodo L–M y nodo R).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # fmt: off
    #              VL                     VM                  VR
    A = np.array([[1 / (2j) + 1 / 2,      1 / 4 + 1 / (-4j),  -1 / (2j) - 1 / 4],   # supernodo L–M
                  [-1 / (2j) - 0.2,       -1 / 4,             1 / (2j) + 1 / 4],    # nodo R (entra 0.2·VL)
                  [1,                     -1,                 0]])                  # VL − VM = 12
    # fmt: on
    Vo, VM, VR = np.linalg.solve(A, np.array([0, 0, 12]))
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
