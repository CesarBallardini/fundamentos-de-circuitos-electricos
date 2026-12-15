"""Problema 10.87 (Alexander y Sadiku, 3.ª ed., sección 10.8): tensiones de nodo con dos fuentes de corriente.

Figura 10.129: fuente de 4∠0° A que entra en el nodo 1; de 1 a tierra 8 Ω; de 1 a 2 −j4 Ω y 2 Ω en serie; de 2 a
tierra j6 Ω; de 2 a 3 1 Ω; de 3 a tierra −j2 Ω; una fuente de 2∠0° A que sale de 3, y de 1 a 3 j10 Ω.

Matriz de admitancias de 3 × 3.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Y12 = 1 / (2 - 4j)  # rama 1–2
    Y13 = 1 / (10j)  # rama 1–3
    # fmt: off
    #              V1                    V2                      V3
    A = np.array([[1 / 8 + Y12 + Y13,    -Y12,                   -Y13],                        # nodo 1
                  [-Y12,                 Y12 + 1 / (6j) + 1,     -1],                          # nodo 2
                  [-Y13,                 -1,                     Y13 + 1 + 1 / (-2j)]])        # nodo 3
    # fmt: on
    V1, V2, V3 = np.linalg.solve(A, np.array([4, 0, -2]))
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
        'V3 [V]': V3,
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
