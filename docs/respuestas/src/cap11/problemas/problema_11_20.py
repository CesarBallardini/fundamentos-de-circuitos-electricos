"""Problema 11.20 (Alexander y Sadiku, 3.ª ed., sección 11.3): resistencia de carga con una fuente controlada.

Fasores de pico. La fuente 120∠0° V hace circular Io por 40 Ω hasta el nodo b, del que bajan j20 Ω y −j10 Ω; una
fuente de tensión controlada 4Io (+ en b) lleva al nodo c, con −j10 Ω a tierra, y la carga resistiva RL va entre c
y tierra. Incógnitas Vb e Io (Vc = Vb − 4Io): con la fuente, Vc = VTh; con la fuente en cortocircuito y 1 A en c,
Vc = ZTh. RL = |ZTh| y P = ½|VTh/(ZTh + RL)|²RL.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ZL, ZC = 20j, 1 / (1j * 0.1)  # Ω: j20 y −j10
    # Incógnitas [Vb, Io]: Io = (Vs − Vb)/40; LCK en b y en c, con Vc = Vb − 4Io.
    # fmt: off
    Y = np.array([
        [1 / 40,                        1],
        [1 / ZL + 1 / ZC + 1 / ZC,     -4 / ZC - 1],
    ])
    # fmt: on
    Vb, Io = np.linalg.solve(Y, np.array([120 / 40, 0]))
    VTh = Vb - 4 * Io
    Vb, Io = np.linalg.solve(Y, np.array([0, 1]))
    ZTh = complex(Vb - 4 * Io)
    RL = abs(ZTh)
    return {'ZTh [Ω]': ZTh, 'RL [Ω]': RL, 'Pmáx [W]': 0.5 * abs(VTh / (ZTh + RL)) ** 2 * RL}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
