"""Ejemplo 2.7 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK en un nodo con una fuente dependiente.

Circuito de la figura 2.25: entre el nodo a y la referencia hay tres ramas en paralelo: una fuente de corriente
controlada por corriente que empuja 0.5·io hacia a, el resistor de 4 Ω (por el que baja io, con vo positiva arriba)
y una fuente de 3 A que también empuja hacia a.

Planteo nodal (MNA) con la corriente de control io como incógnita más: una fila de LCK en a y una fila con la ley de
Ohm del resistor, que define io. La suma de las potencias absorbidas por los tres elementos es cero.

Respuesta del libro: io = 6 A, vo = 24 V.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Arma el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vo     io
    A = np.array([[1/4,  -0.5],   # nodo a: vo/4 − 0.5·io = 3 (sale por R, entran las fuentes)
                  [1/4,  -1.0]])  # control: io = vo/4
    # fmt: on
    b = np.array([3.0, 0.0])
    vo, io = linalg.solve(A, b)
    potencias = [
        vo**2 / 4,  # R 4 Ω
        vo * (-3.0),  # fuente de 3 A: empuja hacia a, sale por su terminal de arriba
        vo * (-0.5 * io),  # fuente dependiente 0.5io
    ]
    suma = round(sum(potencias), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    return {'io [A]': io, 'vo [V]': vo, 'suma de potencias absorbidas [W]': suma}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
