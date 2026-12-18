"""Ejemplo 2.11 (Alexander y Sadiku, 3.ª ed., sección 2.6, pp. 49–50): conductancia equivalente.

Figura 2.40 a), con los valores en siemens: entre los terminales a y b, una conductancia de 6 S; de a, 5 S hasta el
nodo m, y de m a b, 8 S y 12 S en paralelo. Se resuelve directamente con las conductancias: se inyecta 1 A en a y
G·v = i da la tensión de a, que en volts es la resistencia equivalente en ohms; su inversa es G_eq.

Respuesta del libro: G_eq = 10 S (R_eq = 0.1 Ω).
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Forma la matriz de conductancias de los nodos a y m y devuelve G_eq y R_eq, con la unidad en la clave."""
    # fmt: off
    #               a        m
    G = np.array([[6 + 5,   -5.0],          # nodo a: 6 S a b y 5 S a m
                  [-5.0,    5 + 8 + 12]])   # nodo m: 5 S a a, 8 S y 12 S a b
    # fmt: on
    v_a, _ = linalg.solve(G, np.array([1.0, 0.0]))  # 1 A que entra por a
    return {'G_eq [S]': 1 / v_a, 'R_eq [Ω]': v_a}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
