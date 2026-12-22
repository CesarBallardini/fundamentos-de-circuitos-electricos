"""Problema de práctica 4.9 (Alexander y Sadiku, 3.ª ed., sección 4.5, p. 143): Thevenin con una fuente controlada.

Circuito de la figura 4.34: fuente de 6 V y 5 Ω hasta el nodo m; en m, una fuente controlada de corriente 1.5Ix que
inyecta desde tierra; Ix circula de m al terminal a por un resistor de 3 Ω; 4 Ω de a a b (la referencia).

Planteo: LCK en m y en a con Ix = (vm − va)/3 y una corriente de prueba ip inyectada en a; VTh es va con ip = 0 y
RTh lo que sube va con ip = 1 A. Comprobación: la corriente de cortocircuito, con va = 0, da VTh/isc = RTh.

Respuesta del libro: VTh = 5.33 V, RTh = 0.44 Ω.
"""

import sys

import numpy as np


def resolver():
    """Thevenin entre a y b, y la corriente de cortocircuito, con la unidad en la clave."""
    # fmt: off
    #              vm               va
    G = np.array([[1/5 - 1.5/3 + 1/3, 1.5/3 - 1/3],  # nodo m: (vm − 6)/5 + Ix − 1.5Ix = 0
                  [-1/3,              1/3 + 1/4]])   # nodo a: va/4 − Ix = ip
    # fmt: on
    _, va0 = np.linalg.solve(G, np.array([6 / 5, 0.0]))
    _, va1 = np.linalg.solve(G, np.array([6 / 5, 1.0]))
    vm_cc = (6 / 5) / G[0, 0]  # con va = 0 sólo queda la ecuación del nodo m
    return {
        'VTh [V]': va0,
        'RTh [Ω]': va1 - va0,
        'isc [A]': vm_cc / 3,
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
