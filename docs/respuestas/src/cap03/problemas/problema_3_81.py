"""Problema 3.81 (Alexander y Sadiku, 3.ª ed., sección 3.8): el ejemplo 3.4 en ngspice.

El circuito del ejemplo 3.4 (figura 3.12): 2 Ω de 1 a tierra; 20 V (+ en 1, − en 2); 10 A que entran a 2; 6 Ω de 2
a 3; 4 Ω de 3 a tierra; fuente controlada 3vx (+ en 3, − en 4); 1 Ω de 4 a tierra; 3 Ω de 1 a 4 (vx, + en 1). En la
netlist, 3vx es una E de ganancia 3 controlada por v1 − v4. Dos supernodos (1–2 y 3–4) y sus dos restricciones.

El enunciado pide PSpice; aquí, ngspice: la netlist es la pestaña SPICE, y Python y Octave resuelven el mismo
circuito por análisis nodal.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1         v2    v3         v4
    A = np.array([[1/2 + 1/3, 1/6,  -1/6,      -1/3],     # supernodo 1–2: entran 10 A
                  [-1/3,      -1/6, 1/6 + 1/4, 1 + 1/3],  # supernodo 3–4
                  [1,         -1,   0,         0],        # fuente de 20 V: v1 − v2 = 20
                  [-3,        0,    1,         2]])       # fuente controlada: v3 − v4 = 3(v1 − v4)
    # fmt: on
    b = np.array([10, 0, 20, 0])
    v1, v2, v3, v4 = np.linalg.solve(A, b)
    return {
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
