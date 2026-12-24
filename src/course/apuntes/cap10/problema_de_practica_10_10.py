"""Problema de práctica 10.10 (Alexander y Sadiku, 3.ª ed., sección 10.6, p. 430): equivalente de Norton.

Figura 10.30 (dada con impedancias): fuente de 20∠0° V (+ arriba) en el nodo L; de L, por arriba, 4 Ω y j2 Ω en
serie hasta el terminal a; de L, 8 Ω hasta el nodo M, al que entra desde abajo una fuente de 4∠−90° A; de M, 1 Ω y
−j3 Ω en serie hasta a; entre a y b, la carga de 10 Ω y −j5 Ω en serie, por la que circula Io; b es la línea
inferior.

Planteo: ZN con las fuentes anuladas (la de tensión en corto, la de corriente abierta): (4 + j2) ∥ (8 + 1 − j3).
IN: a y b en corto; ecuación nodal en M y suma de las corrientes que llegan a a. Io: divisor de corriente con la
carga. Comprobación: ecuaciones nodales del circuito completo, con la carga conectada.

Respuesta del libro: ZN = 3.176 + j0.706 Ω, IN = 8.396∠−32.68° A, Io = 1.971∠−2.101° A.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Za, Zm, Zc = 4 + 2j, 1 - 3j, 10 - 5j
    Is = -4j  # 4∠−90° A
    ZN = 1 / (1 / Za + 1 / (8 + Zm))
    VM = (Is + 20 / 8) / (1 / 8 + 1 / Zm)  # nodo M con a en corto a tierra
    IN = 20 / Za + VM / Zm
    Io = IN * ZN / (ZN + Zc)
    # Comprobación: nodos M y a del circuito completo, con la carga entre a y b.
    # fmt: off
    A = np.array([[1 / 8 + 1 / Zm,   -1 / Zm],
                  [-1 / Zm,          1 / Zm + 1 / Za + 1 / Zc]])
    # fmt: on
    _, Va = np.linalg.solve(A, np.array([Is + 20 / 8, 20 / Za]))
    return {'ZN [Ω]': ZN, 'IN [A]': IN, 'Io [A]': Io, 'Io con el circuito completo [A]': complex(Va / Zc)}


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
