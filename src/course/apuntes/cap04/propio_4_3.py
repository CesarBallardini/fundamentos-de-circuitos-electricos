"""Ejemplo propio 4.3 (apuntes del capítulo 4, sección 4.4): reducción de una escalera.

Fuente de 36 V (+ hacia A) en serie con 6 Ω de la referencia al nodo A; 12 Ω de A a la referencia; 2 Ω de A a B;
fuente de 3 A de la referencia hacia B; carga de 12 Ω de B a la referencia.

Planteo: transformaciones de fuente hasta una fuente de corriente en paralelo con la carga; comprobación nodal.

Resultado de los apuntes: vB = 28 V, vA = 26.67 V; la fuente de 36 V entrega 56 W y la de 3 A, 84 W.
"""

import sys

import numpy as np


def resolver():
    """La reducción por transformaciones, la comprobación nodal y las potencias, con la unidad en la clave."""
    i1, r1 = 36 / 6, 6.0  # 36 V con 6 Ω pasa a 6 A con 6 Ω
    r2 = 1 / (1 / r1 + 1 / 12)  # Ω, en paralelo con los 12 Ω
    e2, r3 = i1 * r2, r2 + 2  # de vuelta a la forma de tensión, y en serie con los 2 Ω
    i_b, r_b = e2 / r3 + 3, 1 / (1 / r3 + 1 / 12)  # en B: las dos fuentes y los dos resistores en paralelo
    v_b = i_b * r_b
    # fmt: off
    G = np.array([[1/6 + 1/12 + 1/2, -1/2],
                  [-1/2,              1/2 + 1/12]])
    # fmt: on
    v_a, v_b_nodal = np.linalg.solve(G, np.array([36 / 6, 3.0]))
    return {
        'vB [V]': v_b,
        'vB nodal [V]': v_b_nodal,
        'vA [V]': v_a,
        'P de 36 V [W]': 36 * (36 - v_a) / 6,
        'P de 3 A [W]': 3 * v_b_nodal,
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
