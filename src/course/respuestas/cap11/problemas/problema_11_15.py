"""Problema 11.15 (Alexander y Sadiku, 3.ª ed., sección 11.3): máxima transferencia con una fuente controlada.

Fasores de pico. La fuente 12∠0° V alimenta, por 1 Ω, el nodo b (Vo = Vb), del que bajan j1 Ω y sale −j1 Ω
hacia el nodo c; en c, la fuente controlada 2Vo inyecta corriente, y allí va la carga. Nodal en b y c (la fuente
controlada queda en la matriz): con la fuente, Vc = VTh; con la fuente en cortocircuito y 1 A en c, Vc = ZTh.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = 12.0  # V, pico
    ZL, ZC = 1j, 1 / 1j  # Ω: j1 y −j1
    # Incógnitas [Vb, Vc]; la fuente 2Vb entra a c (pasa a la izquierda con signo menos).
    # fmt: off
    Y = np.array([
        [1 + 1 / ZL + 1 / ZC, -1 / ZC],
        [-1 / ZC - 2,          1 / ZC],
    ])
    # fmt: on
    VTh = np.linalg.solve(Y, np.array([Vs, 0]))[1]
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
