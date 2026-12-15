"""Problema 10.11 (Alexander y Sadiku, 3.ª ed., sección 10.2): dos nodos y una fuente controlada por corriente.

Figura 10.60: fuente de 4∠0° V en el nodo A; de A al nodo C un capacitor de −j5 Ω (corriente Io, de A hacia C);
de A a B y de B a C, resistores de 2 Ω; una fuente controlada 2Io que entra en B, y de C a tierra un inductor
de j8 Ω.

Incógnitas VB, VC e Io. LCK en B: (4 − VB)/2 + 2Io = (VB − VC)/2; en C: Io + (VB − VC)/2 = VC/(j8); y la
corriente del capacitor, Io = (4 − VC)/(−j5).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # fmt: off
    #              VB         VC                 Io
    A = np.array([[1 / 2 + 1 / 2, -1 / 2,           -2],   # nodo B (entra 2·Io)
                  [-1 / 2,    1 / 2 + 1 / (8j),    -1],      # nodo C (entra Io)
                  [0,         1 / (-5j),          1]])     # Io = (4 − VC)/(−j5)
    # fmt: on
    b = np.array([4 / 2, 0, 4 / (-5j)])
    VB, VC, Io = np.linalg.solve(A, b)
    return {
        'Io [A]': Io,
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
