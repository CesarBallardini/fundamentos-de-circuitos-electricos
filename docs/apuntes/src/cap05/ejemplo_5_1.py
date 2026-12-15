"""Ejemplo 5.1 (Alexander y Sadiku, 3.ª ed., sección 5.2, pp. 178–179): inversor con el modelo de ganancia finita.

Figura 5.6: un 741 (A = 2×10⁵, Ri = 2 MΩ, Ro = 50 Ω) como inversor; vs = 2 V llega por 10 kΩ a la entrada
inversora (nodo 1) y 20 kΩ une el nodo 1 con la salida O; la entrada no inversora va a tierra. Con el modelo,
Ri va del nodo 1 a tierra y la salida es la fuente A·vd detrás de Ro, con vd = 0 − v1. Incógnitas: v1 y vo.
LCK en el nodo 1 (corrientes que salen): (v1 − vs)/10k + v1/Ri + (v1 − vo)/20k = 0; en el nodo O:
(vo − v1)/20k + (vo + A·v1)/Ro = 0. El término A/Ro vuelve asimétrica la matriz: es la fuente controlada.
i es la corriente del resistor de 20 kΩ, del nodo 1 a la salida.

Respuesta del libro: vo/vs = −1.9999699, vo = −3.9999398 V, i = 0.19999 mA, v1 = 20.066667 µV (el libro redondea
una ecuación; sin redondear, v1 = 20.05 µV).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    A, Ri, Ro = 2e5, 2e6, 50.0  # modelo del 741
    vs = 2.0
    # fmt: off
    #                v1                              vo
    M = np.array([[1 / 10e3 + 1 / Ri + 1 / 20e3,  -1 / 20e3],         # nodo 1
                  [-1 / 20e3 + A / Ro,             1 / 20e3 + 1 / Ro]])  # nodo O
    # fmt: on
    b = np.array([vs / 10e3, 0.0])
    v1, vo = np.linalg.solve(M, b)
    return {'v1 [µV]': v1 * 1e6, 'vo [V]': vo, 'vo/vs': vo / vs, 'i [mA]': (v1 - vo) / 20e3 * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
