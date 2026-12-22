"""Problema de práctica 4.10 (Alexander y Sadiku, 3.ª ed., sección 4.5, p. 145): resistencia de Thevenin negativa.

Circuito de la figura 4.36: 5 Ω del nodo x a b (la referencia), con la tensión vx; 10 Ω de x al nodo p; una fuente
controlada 4vx con el + en p y el − en el terminal a; 15 Ω de a a b.

Planteo: sin fuentes independientes, VTh = 0. Con 1 A inyectado en a: LCK en x, LCK en el supernodo {p, a} y la
ecuación de la fuente, vp − va = 4vx; RTh = va.

Respuesta del libro: VTh = 0 V, RTh = −7.5 Ω.
"""

import sys

import numpy as np


def resolver():
    """VTh y RTh entre a y b, con la unidad en la clave."""
    # fmt: off
    #              vx            vp     va
    G = np.array([[1/5 + 1/10,  -1/10,  0],      # nodo x: vx/5 + (vx − vp)/10 = 0
                  [-1/10,        1/10,  1/15],   # supernodo {p, a}: (vp − vx)/10 + va/15 = ip
                  [-4,           1,    -1]])     # fuente controlada: vp − va = 4vx
    # fmt: on
    v_th = np.linalg.solve(G, np.zeros(3))[2] + 0.0  # + 0.0 convierte −0 en 0
    r_th = np.linalg.solve(G, np.array([0.0, 1.0, 0.0]))[2] - v_th
    return {
        'VTh [V]': v_th,
        'RTh [Ω]': r_th,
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
