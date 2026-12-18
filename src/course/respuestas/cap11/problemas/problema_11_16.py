"""Problema 11.16 (Alexander y Sadiku, 3.ª ed., sección 11.3): máxima transferencia con una fuente controlada.

10 cos 4t V (pico) alimenta, por 2 Ω, el nodo b, del que bajan 1/20 F (−j5 Ω, con vo) y sale 4 Ω hacia el
nodo c, con 1 H (j4 Ω) a tierra; en paralelo con el de 4 Ω, una fuente controlada lleva 0.5vo de b a c. La carga va
entre c y tierra. Nodal en b y c: VTh con la fuente, ZTh con la fuente en cortocircuito y 1 A en c.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs, omega = 10.0, 4.0  # V (pico), rad/s
    ZC, ZL = 1 / (1j * omega / 20), 1j * omega * 1  # Ω: −j5 y j4
    # Incógnitas [Vb, Vc]; la fuente 0.5Vb sale de b y entra a c.
    # fmt: off
    Y = np.array([
        [1 / 2 + 1 / ZC + 1 / 4 + 0.5, -1 / 4],
        [-1 / 4 - 0.5,                   1 / 4 + 1 / ZL],
    ])
    # fmt: on
    VTh = np.linalg.solve(Y, np.array([Vs / 2, 0]))[1]
    ZTh = complex(np.linalg.solve(Y, np.array([0, 1]))[1])
    return {'ZTh [Ω]': ZTh, 'ZL [Ω]': ZTh.conjugate(), 'Pmáx [W]': abs(VTh) ** 2 / (8 * ZTh.real)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
