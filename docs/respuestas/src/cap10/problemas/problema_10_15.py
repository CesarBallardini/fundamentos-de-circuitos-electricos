"""Problema 10.15 (Alexander y Sadiku, 3.ª ed., sección 10.2): dos fuentes independientes y una controlada.

Figura 10.64: fuente de 20∠−90° V con 2 Ω en serie hasta el nodo A; de A a tierra −j2 Ω (corriente I); de A a B
un inductor de j1 Ω y una fuente de 5∠0° A que va de A hacia B; una fuente controlada 2I que entra en B, y de B
a tierra 4 Ω.

LCK en A: (Vs − VA)/2 = VA/(−j2) + (VA − VB)/(j1) + 5; en B: (VA − VB)/(j1) + 5 + 2I = VB/4, con
I = VA/(−j2).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = -20j  # 20∠−90° V
    # fmt: off
    #              VA                             VB
    A = np.array([[1 / 2 + 1 / (-2j) + 1 / (1j),    -1 / (1j)],          # nodo A
                  [-1 / (1j) - 2 / (-2j),            1 / (1j) + 1 / 4]])  # nodo B (entra 2I = 2·VA/(−j2))
    # fmt: on
    VA, VB = np.linalg.solve(A, np.array([Vs / 2 - 5, 5]))
    I_C = VA / (-2j)  # la corriente I del capacitor
    return {
        'I [A]': I_C,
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
