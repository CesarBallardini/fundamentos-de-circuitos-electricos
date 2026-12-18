"""Problema 11.12 (Alexander y Sadiku, 3.ª ed., sección 11.3): carga para la máxima transferencia de potencia.

Fasores de pico. La fuente 40∠0° V (nodo a) alimenta j2 Ω de a a c, 4 Ω de a a b, −j3 Ω de b a c y 5 Ω de c a
tierra; la carga va entre b y tierra. La matriz nodal Y de b y c sirve dos veces: con la fuente, Vb a circuito
abierto es VTh; con la fuente en cortocircuito y 1 A inyectado en b, Vb es ZTh. ZL = ZTh*, Pmáx = |VTh|²/(8RTh).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = 40.0  # V, pico
    ZL, ZC = 2j, 1 / (1j / 3)  # Ω: j2 y −j3
    # Incógnitas [Vb, Vc]
    # fmt: off
    Y = np.array([
        [1 / 4 + 1 / ZC, -1 / ZC],
        [-1 / ZC,        1 / ZL + 1 / ZC + 1 / 5],
    ])
    # fmt: on
    VTh = np.linalg.solve(Y, np.array([Vs / 4, Vs / ZL]))[0]
    ZTh = np.linalg.solve(Y, np.array([1, 0]))[0]
    return {'ZTh [Ω]': complex(ZTh), 'ZL [Ω]': complex(ZTh).conjugate(), 'Pmáx [W]': abs(VTh) ** 2 / (8 * ZTh.real)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
