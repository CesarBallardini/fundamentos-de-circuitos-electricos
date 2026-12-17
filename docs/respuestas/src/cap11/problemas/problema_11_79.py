"""Problema 11.79 (Alexander y Sadiku, 3.ª ed., sección 11.9): wattímetro ante una red con fuente controlada.

10 cos 100t V alimenta, por 40 Ω, la bobina de corriente (de b a c), con la de tensión en c; entre c y d van
20 Ω (con io) y 10 mH (j1 Ω) en paralelo, una fuente controlada extrae 2io de c hacia tierra y de d baja 500 µF
(−j20 Ω). Fasores eficaces; nodal en c y d con io = (Vc − Vd)/20; P = Re(Vc Ibc*), con Ibc = (Vs − Vc)/40.
"""

import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 100.0  # rad/s
    Vs = 10 / math.sqrt(2)  # V rms
    ZL, ZC = 1j * omega * 10e-3, 1 / (1j * omega * 500e-6)  # Ω: j1 y −j20
    # Incógnitas [Vc, Vd]; en c salen io = (Vc − Vd)/20 por el resistor y 2io por la fuente controlada.
    # fmt: off
    Y = np.array([
        [1 / 40 + 3 / 20 + 1 / ZL, -3 / 20 - 1 / ZL],
        [-1 / 20 - 1 / ZL,           1 / 20 + 1 / ZL + 1 / ZC],
    ])
    # fmt: on
    Vc, Vd = np.linalg.solve(Y, np.array([Vs / 40, 0]))
    Ibc = (Vs - Vc) / 40
    return {'P wattímetro [W]': float((Vc * Ibc.conjugate()).real)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
