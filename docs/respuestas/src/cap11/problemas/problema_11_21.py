"""Problema 11.21 (Alexander y Sadiku, 3.ª ed., sección 11.3): resistencia de carga para la máxima potencia.

Fasores de pico. La fuente 120∠60° V alimenta, por 100 Ω, el nodo m, del que bajan 40 + j30 Ω y sale −j10 Ω
hacia el nodo a; de a bajan 50 Ω y la carga resistiva, y una fuente de 2∠90° A entra a a. Nodal en m y a: con
las fuentes, Va = VTh; con ellas pasivadas y 1 A en a, Va = ZTh. R = |ZTh| y P = ½|VTh/(ZTh + R)|²R.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(120, math.radians(60))  # V, pico
    Zrl, ZC = 40 + 30j, 1 / (1j * 0.1)  # Ω: 40 + j30 y −j10
    # Incógnitas [Vm, Va]
    # fmt: off
    Y = np.array([
        [1 / 100 + 1 / Zrl + 1 / ZC, -1 / ZC],
        [-1 / ZC,                     1 / ZC + 1 / 50],
    ])
    # fmt: on
    VTh = np.linalg.solve(Y, np.array([Vs / 100, 2j]))[1]
    ZTh = complex(np.linalg.solve(Y, np.array([0, 1]))[1])
    R = abs(ZTh)
    return {'ZTh [Ω]': ZTh, 'R [Ω]': R, 'Pmáx [W]': 0.5 * abs(VTh / (ZTh + R)) ** 2 * R}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
