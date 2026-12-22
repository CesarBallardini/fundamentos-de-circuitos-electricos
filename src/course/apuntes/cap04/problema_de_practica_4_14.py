"""Problema de práctica 4.14 (Alexander y Sadiku, 3.ª ed., sección 4.9, p. 154): la práctica 4.9 con el simulador.

Circuito de la figura 4.34: fuente de 6 V y 5 Ω hasta el nodo m; en m, una fuente controlada de corriente 1.5Ix que
inyecta desde tierra; Ix circula de m al terminal a por un resistor de 3 Ω; 4 Ω de a a b (la referencia).

Planteo: como en el ejemplo 4.14, dos puntos de cada barrido de una fuente de prueba en a: una de corriente
(0 y 1 A) da VTh y RTh; una de tensión (0 y 1 V) da IN y la pendiente GN = 1/RTh.

Respuesta del libro: VTh = 5.33 V, RTh = 0.44 Ω.
"""

import sys

import numpy as np


def resolver():
    """Los cuatro puntos de los barridos de prueba en a; devuelve los equivalentes, con la unidad en la clave."""
    # fmt: off
    #              vm               va
    G = np.array([[1/5 - 1.5/3 + 1/3, 1.5/3 - 1/3],  # nodo m: (vm − 6)/5 + Ix − 1.5Ix = 0
                  [-1/3,              1/3 + 1/4]])   # nodo a: va/4 − Ix = ip
    # fmt: on

    def va_con_corriente(ip):
        return np.linalg.solve(G, np.array([6 / 5, ip]))[1]

    def corriente_con_tension(vp):
        # va = vp es dato: la fila de m da vm, y sale del circuito por a Ix − va/4.
        vm = (6 / 5 - G[0, 1] * vp) / G[0, 0]
        return (vm - vp) / 3 - vp / 4

    return {
        'VTh [V]': va_con_corriente(0.0),
        'RTh [Ω]': va_con_corriente(1.0) - va_con_corriente(0.0),
        'IN [A]': corriente_con_tension(0.0),
        'GN [S]': corriente_con_tension(0.0) - corriente_con_tension(1.0),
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
