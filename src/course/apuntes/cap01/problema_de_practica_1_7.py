"""Problema de práctica 1.7 (Alexander y Sadiku, 3.ª ed., sección 1.6, p. 17): potencia de cada elemento.

Circuito de la figura 1.16: elemento 1 a la izquierda (5 V, + arriba, entrega 8 A por su terminal +, nodo l);
fuente de 2 V entre los nodos l (+) y m (−), recorrida por los 8 A; fuente de tensión controlada por corriente 0.6·I
del nodo m (+) a tierra, por la que bajan 3 A; elemento 4 del nodo m a tierra (3 V, + arriba), por el que baja
I = 5 A.

Los elementos 1 y 4 se modelan con fuentes de corriente de 8 A y 5 A, como en la netlist. Incógnitas: vl, vm y la
corriente iH que baja por la fuente controlada. La potencia absorbida de cada elemento sale de la convención pasiva,
y su suma es cero.

Respuesta del libro: p1 = −40 W, p2 = 16 W, p3 = 9 W, p4 = 15 W.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las potencias, con la unidad en la clave."""
    i1, i_ctrl = 8.0, 5.0  # A: corriente del elemento 1 y corriente de control I (elemento 4)
    # fmt: off
    #              vl    vm    iH
    A = np.array([[0.0,  0.0,  1.0],   # nodo m: llegan 8 A por la fuente de 2 V; salen iH e I
                  [1.0, -1.0,  0.0],   # fuente de 2 V: vl − vm = 2
                  [0.0,  1.0,  0.0]])  # fuente controlada: vm = 0.6·I
    # fmt: on
    b = np.array([i1 - i_ctrl, 2.0, 0.6 * i_ctrl])
    vl, vm, i_h = np.linalg.solve(A, b)
    p1 = -vl * i1  # los 8 A salen por el terminal + del elemento 1
    p2 = (vl - vm) * i1  # los 8 A entran por el + de la fuente de 2 V
    p3 = vm * i_h  # iH entra por el + de la fuente controlada
    p4 = vm * i_ctrl  # I entra por el + del elemento 4
    suma = round(p1 + p2 + p3 + p4, 9) + 0.0  # sin el ruido de redondeo (ni −0)
    return {'p1 [W]': p1, 'p2 [W]': p2, 'p3 [W]': p3, 'p4 [W]': p4, 'suma de potencias absorbidas [W]': suma}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
