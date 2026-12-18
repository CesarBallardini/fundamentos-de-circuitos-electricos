"""Problema 10.73 (Alexander y Sadiku, 3.ª ed., sección 10.7): impedancia de entrada de un filtro de Sallen-Key.

Figura 10.116: la fuente Vs con R1 = 10 kΩ llega al nodo M; de M a P, R2 = 20 kΩ; de P a tierra, C2 = 20 nF; de M a
la salida, C1 = 10 nF; un seguidor copia VP en la salida. ω = 5000 rad/s.

Con Vs = 1 V: nodo P, (VM − Vo)/R2 = jωC2·Vo (VP = Vo); nodo M, (Vs − VM)/R1 = (VM − Vo)/R2 + jωC1(VM − Vo).
Is = (Vs − VM)/R1 y Zen = Vs/Is, en kΩ.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w = 5000.0  # rad/s
    R1, R2, C1, C2 = 10e3, 20e3, 10e-9, 20e-9
    # fmt: off
    #              VM                               Vo
    A = np.array([[1 / R2,                          -(1 / R2 + 1j * w * C2)],   # nodo P (VP = Vo)
                  [1 / R1 + 1 / R2 + 1j * w * C1,   -(1 / R2 + 1j * w * C1)]])  # nodo M
    # fmt: on
    VM, Vo = np.linalg.solve(A, np.array([0, 1 / R1]))  # con Vs = 1 V
    Is = (1 - VM) / R1
    Zen_k = 1 / Is / 1e3
    return {
        'Zen [kΩ]': Zen_k,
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
