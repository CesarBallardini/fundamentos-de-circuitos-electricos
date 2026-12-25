"""Problema de práctica 13.9 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 580): un ideal que no se puede reflejar.

Figura 13.40: fuente de 60∠0° V y 4 Ω hasta el nodo a, borne con punto del primario de un ideal 1:2; el secundario
tiene el punto abajo, en la línea común, y su borne superior b pasa por 2 Ω al nodo c; de c bajan 8 Ω a la línea
común, y otro resistor de 8 Ω, con Vo (+ a la izquierda), une a con c. El resistor superior une los dos lados.
Ideal: Vb = −2 Va (V2 con el + en el terminal sin punto); la corriente I1 que entra por el punto del primario y la
que sale por b, Ib, cumplen Ib = −I1/2. Nodos a, b, c con I1 como incógnita adicional. Comprobación: la potencia de
la fuente es la de los cuatro resistores, y el transformador transfiere sin absorber.

Respuesta del libro: Vo = 24 V.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs = 60.0
    # Incógnitas: Va, Vc, I1 (Vb = −2 Va; la corriente que sale por b hacia el resistor de 2 Ω es −I1/2).
    # fmt: off
    A = np.array([
        [1 / 4 + 1 / 8, -1 / 8,                     1],    # nodo a: (60 − Va)/4 = (Va − Vc)/8 + I1
        [-1,            -1 / 2,                     0.5],  # borne b: (Vb − Vc)/2 = −I1/2
        [1 / 8 - 1,     -(1 / 8 + 1 / 2 + 1 / 8),  0],    # nodo c: (Va − Vc)/8 + (Vb − Vc)/2 = Vc/8
    ])
    # fmt: on
    b = np.array([Vs / 4, 0, 0])
    Va, Vc, I1 = np.linalg.solve(A, b)
    Vb = -2 * Va
    Ifuente = (Vs - Va) / 4
    P = {
        '4 Ω': 4 * Ifuente**2,
        '8 Ω de arriba': (Va - Vc) ** 2 / 8,
        '2 Ω': (Vb - Vc) ** 2 / 2,
        '8 Ω de abajo': Vc**2 / 8,
    }
    return {
        'Va [V]': float(Va),
        'Vb [V]': float(Vb),
        'Vc [V]': float(Vc),
        'I1 [A]': float(I1),
        'Vo [V]': float(Va - Vc),
        'P fuente [W]': float(Vs * Ifuente),
        'P resistores [W]': float(sum(P.values())),
        'P primario [W]': float(Va * I1),
        'P secundario, entregada [W]': float(Vb * (-I1 / 2)),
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
