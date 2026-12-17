"""Ejemplo 2.6 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK en un lazo con una fuente dependiente.

Circuito de la figura 2.23: un solo lazo con la fuente de 12 V (+ arriba, a la izquierda), el resistor de 4 Ω arriba,
la fuente de tensión controlada por tensión 2·vo (+ a la izquierda), la fuente de 4 V a la derecha (+ abajo) y el
resistor de 6 Ω abajo, con vo positiva en su extremo izquierdo.

Planteo por lazos: la corriente de lazo i (horaria) y, como en el análisis nodal modificado, la variable de control
vo como incógnita más, con su propia fila (la ley de Ohm del resistor de 6 Ω: vo = −6i). La suma de las potencias
absorbidas por los cinco elementos, con la convención pasiva, es cero: la potencia se conserva.

Respuesta del libro: i = −8 A, vo = 48 V.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i       vo
    A = np.array([[4 + 6,  2.0],   # lazo: −12 + 4i + 2vo − 4 + 6i = 0
                  [6.0,    1.0]])  # control: vo = −6i
    # fmt: on
    b = np.array([12.0 + 4.0, 0.0])
    i, vo = linalg.solve(A, b)
    potencias = [
        4 * i**2,  # R 4 Ω
        6 * i**2,  # R 6 Ω
        12 * (-i),  # fuente de 12 V: i sale por su terminal +
        2 * vo * i,  # fuente dependiente 2vo: i entra por su terminal +
        4 * (-i),  # fuente de 4 V: i entra por su terminal − (arriba)
    ]
    suma = round(sum(potencias), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    return {'i [A]': i, 'vo [V]': vo, 'suma de potencias absorbidas [W]': suma}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
