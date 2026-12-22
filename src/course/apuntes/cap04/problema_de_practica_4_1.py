"""Problema de práctica 4.1 (Alexander y Sadiku, 3.ª ed., sección 4.2, p. 129): proporcionalidad en un divisor.

Circuito de la figura 4.3: fuente de corriente is que inyecta en el nodo 1; 2 Ω del nodo 1 a tierra; 6 Ω del nodo 1
al nodo o; 4 Ω del nodo o a tierra, con la tensión vo.

Planteo: LCK en los nodos 1 y o; la matriz no depende de is, así que vo es proporcional a is.

Respuesta del libro: vo = 10 V con is = 15 A y vo = 20 V con is = 30 A.
"""

import sys

import numpy as np


def resolver():
    """Resuelve el sistema nodal para cada valor de la fuente y devuelve vo, con la unidad en la clave."""
    # fmt: off
    #              v1             vo
    G = np.array([[1/2 + 1/6,    -1/6],         # nodo 1: v1/2 + (v1 − vo)/6 = is
                  [-1/6,          1/6 + 1/4]])  # nodo o: (vo − v1)/6 + vo/4 = 0
    # fmt: on
    resultado = {}
    for i_s in (15.0, 30.0):
        _, vo = np.linalg.solve(G, np.array([i_s, 0.0]))
        resultado[f'vo con {i_s:g} A [V]'] = vo
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
