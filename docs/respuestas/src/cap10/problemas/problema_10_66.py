"""Problema 10.66 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin y Norton con una fuente controlada.

Figura 10.109: con ω = 10 rad/s: fuente de 2 sen 10t A que entra en el nodo A; de A a tierra 10 Ω (tensión vo); de
A al nodo X un capacitor de 10 mF; de X al terminal a una fuente de 12 cos 10t V con el + en a; de a a tierra un
inductor de 1/2 H, y una fuente controlada 2vo que entra en a.

Fasores 2∠−90° A y 12∠0° V; −j10 Ω y j5 Ω. Con VX = Va − 12, LCK en A y en a (la corriente del capacitor sigue
por la fuente de 12 V hasta a). El mismo sistema, con las fuentes independientes anuladas y 1 A que entra en a,
da Zth. IN = Vth/Zth.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ZC = 1 / (1j * 10 * 10e-3)  # −j10 Ω
    ZL = 1j * 10 * 0.5  # j5 Ω
    # fmt: off
    #              VA                  Va
    A = np.array([[1 / 10 + 1 / ZC,    -1 / ZC],              # nodo A
                  [1 / ZC + 2,         -1 / ZC - 1 / ZL]])    # nodo a (entra 2·VA)
    # fmt: on
    Vth = np.linalg.solve(A, np.array([-2j - 12 / ZC, -12 / ZC]))[1]
    Zth = np.linalg.solve(A, np.array([0, -1]))[1]  # fuentes anuladas y 1 A en a
    return {
        'Zth [Ω]': Zth,
        'Vth [V]': Vth,
        'IN [A]': Vth / Zth,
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
