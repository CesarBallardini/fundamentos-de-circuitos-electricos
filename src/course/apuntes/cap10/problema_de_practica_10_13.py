"""Problema de práctica 10.13 (Alexander y Sadiku, 3.ª ed., sección 10.8, p. 434): una fuente dependiente.

Figura 10.37: fuente de 10 cos 3000t (el símbolo es el de una fuente de tensión, + arriba; la figura la rotula en A)
y 2 kΩ hasta el nodo A; de A a tierra, 1 µF; de A, una bobina de 2 H hasta el nodo B, del que baja 1 kΩ con vo
(+ arriba); de A, por arriba, io hacia la derecha por 3 kΩ hasta la fuente de tensión dependiente 2vo (+ arriba).

Planteo: con ω = 3000 rad/s, el capacitor es −j333.33 Ω y la bobina j6 kΩ. Dos ecuaciones nodales (A y B) en kΩ,
V y mA, con la fuente dependiente fijando 2VB en su borne; io = (VA − 2VB)/3 kΩ.

Respuesta del libro: vo = 0.2682 cos(3000t − 154.6°) V, io = 0.544 cos(3000t − 55.12°) mA.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 3000.0
    yc = 1j * w * 1e-6 * 1e3  # 1 µF, en mS: j3
    yl = 1 / (1j * w * 2) * 1e3  # 2 H, en mS: −j/6
    # fmt: off
    #              VA                           VB = vo
    A = np.array([[1 / 2 + yc + yl + 1 / 3,     -yl - 2 / 3],   # nodo A: la rama de 3 kΩ lleva (VA − 2VB)/3
                  [-yl,                         yl + 1]])       # nodo B
    # fmt: on
    VA, VB = np.linalg.solve(A, np.array([10 / 2, 0]))
    return {'Vo [V]': complex(VB), 'Io [mA]': complex((VA - 2 * VB) / 3)}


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
