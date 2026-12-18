"""Problema 3.75 (Alexander y Sadiku, 3.ª ed., sección 3.8): el circuito del 3.58 en ngspice.

El circuito del problema 3.58 (figura 3.103) con la referencia en el nodo inferior B: arcos de 30 Ω entre P y Q, P y
B, Q y B; 10 Ω de P y de Q al nodo central C; 120 V (+ en C) de C a B. Con vC = 120 V, LCK en P y en Q; las
corrientes de lazo son las de los arcos de 30 Ω (i2, la del arco P–Q, da cero y se redondea a 12 decimales).

El enunciado pide PSpice; aquí, ngspice: la netlist es la pestaña SPICE, y Python y Octave resuelven el mismo
circuito por análisis nodal.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vP                  vQ
    A = np.array([[1/30 + 1/30 + 1/10, -1/30],                # nodo P
                  [-1/30,              1/30 + 1/30 + 1/10]])  # nodo Q
    # fmt: on
    b = np.array([120 / 10, 120 / 10])
    vP, vQ = np.linalg.solve(A, b)
    return {
        'i1 [A]': -vP / 30,
        'i2 [A]': round((vP - vQ) / 30, 12) + 0.0,
        'i3 [A]': vQ / 30,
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
