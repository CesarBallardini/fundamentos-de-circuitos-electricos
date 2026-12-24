"""Problema de práctica 10.11 (Alexander y Sadiku, 3.ª ed., sección 10.7, p. 432): un seguidor con dos capacitores.

Figura 10.32: fuente vs = 2 cos 5000t V (+ arriba) y 10 kΩ hasta el nodo X; de X, un capacitor de 10 nF hasta la
salida vo y un resistor de 20 kΩ hasta la entrada no inversora (nodo Y), de la que baja a tierra un capacitor de
20 nF; la entrada inversora está unida a la salida (seguidor), y io sale del amplificador hacia vo.

Planteo: con ω = 5000 rad/s los capacitores son −j20 kΩ y −j10 kΩ; el seguidor da Vo = VY y no toma corriente por
sus entradas. LCK en X y en Y (kΩ, V y mA). La salida no tiene carga: io es la corriente del capacitor de 10 nF, de
vo hacia X. Las respuestas en seno tienen la fase del fasor más 90°.

Respuesta del libro: vo = 0.667 sen 5000t V, io = 66.67 sen 5000t µA.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 5000.0
    Z1 = 1 / (1j * w * 10e-9) / 1e3  # 10 nF, en kΩ: −j20
    Z2 = 1 / (1j * w * 20e-9) / 1e3  # 20 nF, en kΩ: −j10
    # fmt: off
    #              VX                         VY = Vo
    A = np.array([[1 / 10 + 1 / Z1 + 1 / 20,  -1 / Z1 - 1 / 20],   # nodo X
                  [-1 / 20,                   1 / 20 + 1 / Z2]])   # nodo Y (entrada no inversora)
    # fmt: on
    VX, Vo = np.linalg.solve(A, np.array([2 / 10, 0]))
    io = (Vo - VX) / Z1 * 1e3  # mA → µA
    return {'Vo [V]': complex(Vo), 'io [µA]': complex(io)}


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
