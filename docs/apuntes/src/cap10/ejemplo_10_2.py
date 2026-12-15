"""Ejemplo 10.2 (Alexander y Sadiku, 3.ª ed., sección 10.2, p. 416): supernodo en ca.

Circuito de la figura 10.4 (dado con impedancias): fuente de 3∠0° A que entra en el nodo 1, −j3 Ω
del nodo 1 a tierra, 4 Ω entre los nodos 1 y 2, fuente de 10∠45° V entre los nodos 1 (+) y 2 (−), j6 Ω y 12 Ω
del nodo 2 a tierra. El resistor de 4 Ω queda en paralelo con la fuente: no cambia V1 ni V2.

Planteo nodal modificado: incógnitas V1, V2 y la corriente IV de la fuente de tensión (de + a −, por dentro). La
suma de las potencias complejas absorbidas por los seis elementos es cero.

Respuesta del libro: V1 = 25.78∠−70.48° V, V2 = 31.41∠−87.18° V.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    y_c = 1 / (-3j)
    y_4 = 1 / 4
    y_l = 1 / (6j)
    y_12 = 1 / 12
    E = cmath.rect(10, math.radians(45))
    # fmt: off
    #              V1           V2                   IV
    A = np.array([[y_c + y_4,  -y_4,                 1],    # nodo 1: entran 3 A
                  [-y_4,        y_4 + y_l + y_12,   -1],    # nodo 2
                  [1,          -1,                   0]])   # fuente: V1 − V2 = 10∠45°
    # fmt: on
    V1, V2, IV = np.linalg.solve(A, np.array([3, 0, E]))
    # Potencia compleja absorbida, S = ½·V·I* (fasores de pico), con la convención pasiva.
    S = [
        0.5 * V1 * np.conj(y_c * V1),  # −j3 Ω
        0.5 * (V1 - V2) * np.conj(y_4 * (V1 - V2)),  # 4 Ω
        0.5 * V2 * np.conj(y_l * V2),  # j6 Ω
        0.5 * V2 * np.conj(y_12 * V2),  # 12 Ω
        0.5 * (0 - V1) * np.conj(3),  # fuente de 3 A: su corriente va de tierra al nodo 1
        0.5 * (V1 - V2) * np.conj(IV),  # fuente de 10∠45° V: IV entra por su +
    ]
    suma = complex(sum(S))
    suma = complex(round(suma.real, 9) + 0.0, round(suma.imag, 9) + 0.0)  # sin el ruido de redondeo (ni −0)
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
        'suma de potencias complejas absorbidas [VA]': suma,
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
