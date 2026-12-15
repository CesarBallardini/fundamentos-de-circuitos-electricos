"""Problema 10.85 (Alexander y Sadiku, 3.ª ed., sección 10.8): cuatro nodos y una fuente controlada.

Figura 10.127: de T a A 2 Ω; una fuente de 2∠0° A que entra en A; de A a B 1 Ω (tensión Vx = VA − VB); una fuente
controlada 0.25Vx que va de T hacia B; de B a C −j1 Ω; de B a tierra j1 Ω; de T a C 1 Ω (tensión Vo = VT − VC),
y de C a tierra 2 Ω.

Análisis nodal en T, A, B y C; Vo es la tensión del resistor de 1 Ω.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # fmt: off
    #              VT          VA              VB                           VC
    A = np.array([[1 / 2 + 1,  -1 / 2 + 0.25,  -0.25,                       -1],                        # nodo T
                  [-1 / 2,     1 / 2 + 1,      -1,                          0],                         # nodo A
                  [0,          -1 - 0.25,      1 + 1 / (-1j) + 1 / 1j + 0.25, -1 / (-1j)],              # nodo B
                  [-1,         0,              -1 / (-1j),                  1 / (-1j) + 1 + 1 / 2]])    # nodo C
    # fmt: on
    VT, VA, VB, VC = np.linalg.solve(A, np.array([0, 2, 0, 0]))
    Vo = VT - VC
    return {
        'Vo [V]': Vo,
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
