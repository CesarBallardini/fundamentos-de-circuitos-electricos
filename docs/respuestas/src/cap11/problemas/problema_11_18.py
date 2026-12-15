"""Problema 11.18 (Alexander y Sadiku, 3.ª ed., sección 11.3): red de dos fuentes con la carga entre r y tierra.

Fasores de pico. La fuente de 60∠0° V tiene el + en el nodo central c y el − en el superior t; hay 40 Ω de t
a m, 40 Ω de m a c, 80 Ω de c a r, −j10 Ω de t a r, j20 Ω de m a tierra y una fuente de 5∠0° A que entra a c. La
carga va entre r y tierra. Con el supernodo c–t (Vt = Vc − Vs), nodal en c, m y r: con las fuentes, Vr = VTh; con
ellas pasivadas y 1 A inyectado en r, Vr = ZTh.
"""

import sys

import numpy as np


def nodal(vs, i_s, i_prueba):
    """Tensiones [Vc, Vm, Vr] con Vt = Vc − Vs (supernodo c–t), la fuente Is entrando a c y I_prueba a r."""
    ZC, ZL = 1 / (1j * 0.1), 20j  # Ω: −j10 y j20
    # fmt: off
    Y = np.array([
        [1 / 40 + 1 / ZC + 1 / 40 + 1 / 80, -2 / 40,          -1 / ZC - 1 / 80],
        [-2 / 40,                             2 / 40 + 1 / ZL,  0],
        [-1 / 80 - 1 / ZC,                    0,                1 / 80 + 1 / ZC],
    ])
    # fmt: on
    b = np.array([i_s + vs * (1 / 40 + 1 / ZC), -vs / 40, i_prueba - vs / ZC])
    return np.linalg.solve(Y, b)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    VTh = nodal(60.0, 5.0, 0)[2]  # las dos fuentes, sin carga
    ZTh = complex(nodal(0, 0, 1)[2])  # fuentes pasivadas, 1 A en r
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
