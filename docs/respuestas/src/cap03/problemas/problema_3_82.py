"""Problema 3.82 (Alexander y Sadiku, 3.ª ed., sección 3.8): red dada por su lista de elementos.

La red de la netlist del enunciado: R1 = 2 kΩ (1–2), R2 = 4 kΩ (2–0), R3 = 8 kΩ (3–0), R4 = 6 kΩ (3–4), R5 = 3 kΩ
(1–3), 100 V de 4 a tierra (+ en 4), 4 A de tierra al nodo 1, una fuente de corriente de 1 a 3 que vale 2 veces la
corriente de una fuente de 0 V puesta entre el nodo 5 y tierra, y una fuente de tensión (+ en 3, − en 2) que vale
3(v1 − v3). El nodo 5 sólo toca la fuente de 0 V: su corriente es nula y la fuente controlada F1 no aporta. Con
v4 = 100 V, LCK en el nodo 1 y en el supernodo 2–3, más la restricción de la fuente de tensión.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    v4 = 100  # fuente de 100 V
    # fmt: off
    #              v1              v2             v3
    A = np.array([[1/2e3 + 1/3e3,  -1/2e3,        -1/3e3],                 # nodo 1: entran 4 A (F1 lleva 0 A)
                  [-1/2e3 - 1/3e3, 1/2e3 + 1/4e3, 1/3e3 + 1/8e3 + 1/6e3],  # supernodo 2–3
                  [-3,             -1,            4]])                     # fuente controlada: v3 − v2 = 3(v1 − v3)
    # fmt: on
    b = np.array([4, v4 / 6e3, 0])
    v1, v2, v3 = np.linalg.solve(A, b)
    return {
        'red': (
            'R1 de 1 a 2, R2 de 2 a tierra, R3 de 3 a tierra, R4 de 3 a 4, R5 de 1 a 3; 100 V de 4 a tierra; 4 '
            'A que entra a 1; fuente de corriente de 1 a 3 controlada por la corriente del amperímetro de 0 V '
            'del nodo 5; fuente de tensión de 3 (+) a 2 (−) controlada por v1 − v3'
        ),
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
        'v4 [V]': v4,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
