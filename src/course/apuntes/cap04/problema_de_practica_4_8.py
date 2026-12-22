"""Problema de práctica 4.8 (Alexander y Sadiku, 3.ª ed., sección 4.5, p. 142): equivalente de Thevenin y una carga.

Circuito de la figura 4.30: fuente de 12 V y 6 Ω hasta el nodo m; en m, una fuente de 2 A que inyecta; 6 Ω de m al
terminal a; 4 Ω de a a b (la referencia); entre a y b, la carga de 1 Ω con la corriente I.

Planteo: RTh con las fuentes apagadas, (6 + 6) ∥ 4; VTh por análisis nodal con los terminales abiertos; después
I = VTh/(RTh + 1).

Respuesta del libro: VTh = 6 V, RTh = 3 Ω, I = 1.5 A.
"""

import sys

import numpy as np


def resolver():
    """Thevenin a la izquierda de a-b y la corriente de la carga de 1 Ω, con la unidad en la clave."""
    r_th = 1 / (1 / (6 + 6) + 1 / 4)  # Ω
    # fmt: off
    #              vm           va
    G = np.array([[1/6 + 1/6,  -1/6],         # nodo m: (vm − 12)/6 + (vm − va)/6 = 2
                  [-1/6,        1/6 + 1/4]])  # nodo a: (va − vm)/6 + va/4 = 0
    # fmt: on
    _, v_th = np.linalg.solve(G, np.array([12 / 6 + 2, 0.0]))
    return {
        'VTh [V]': v_th,
        'RTh [Ω]': r_th,
        'I [A]': v_th / (r_th + 1),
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
