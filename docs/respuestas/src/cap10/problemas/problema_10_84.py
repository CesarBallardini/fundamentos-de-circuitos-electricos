"""Problema 10.84 (Alexander y Sadiku, 3.ª ed., sección 10.8): fuente de corriente controlada por tensión.

Figura 10.126: de T a A −j2 Ω; una fuente de 3∠0° A que entra en A; de A a B j4 Ω; una fuente controlada 2Vx que va
de T hacia B; de B a tierra 1 Ω (tensión Vx), y de T a tierra 2 Ω (tensión Vo).

Análisis nodal en T, A y B; la fuente controlada extrae 2VB de T y la inyecta en B.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # fmt: off
    #              VT                    VA                        VB
    A = np.array([[1 / (-2j) + 1 / 2,    -1 / (-2j),               2],                      # nodo T (sale 2·VB)
                  [-1 / (-2j),           1 / (-2j) + 1 / (4j),     -1 / (4j)],              # nodo A
                  [0,                    -1 / (4j),                1 / (4j) + 1 - 2]])      # nodo B (entra 2·VB)
    # fmt: on
    Vo, VA, VB = np.linalg.solve(A, np.array([0, 3, 0]))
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
