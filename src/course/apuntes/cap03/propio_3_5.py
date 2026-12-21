"""Ejemplo propio 3.5 (apuntes del capítulo 3, sección 3.6): red de tres barras armada por inspección.

Barras 1, 2 y 3 y la referencia 0. Líneas 1-2 de 2 Ω, 1-3 de 4 Ω y 2-3 de 5 Ω; cargas de 10 Ω en la barra 2 y de
5 Ω en la barra 3; en la barra 1, un generador como fuente de 10 A en paralelo con 20 Ω; en la barra 3, un generador
de 2 A.

Planteo por inspección, G·v = i (siemens y amperes); después se abre la línea 1-3, una corrección de rango uno:
G' = G − g·e·eᵀ, con g = 0.25 S y e = (1, 0, −1).

Resultado de los apuntes: v1 = 44.44 V, v2 = 35.56 V, v3 = 31.11 V; pérdidas en las líneas 87.90 W. Sin la línea 1-3:
v1 = 55.56 V, v2 = 41.11 V, v3 = 25.56 V; pérdidas 152.7 W.
"""

import sys

import numpy as np


def resolver():
    """Plantea los dos sistemas, los resuelve y devuelve las magnitudes, con la unidad en la clave."""
    g12, g13, g23 = 1 / 2, 1 / 4, 1 / 5  # líneas, S
    # fmt: off
    #              v1                 v2                 v3
    G = np.array([[g12 + g13 + 1/20, -g12,              -g13],               # barra 1
                  [-g12,              g12 + g23 + 1/10, -g23],               # barra 2
                  [-g13,              -g23,              g13 + g23 + 1/5]])  # barra 3
    # fmt: on
    i = np.array([10, 0, 2])
    v1, v2, v3 = np.linalg.solve(G, i)
    e = np.array([1, 0, -1])
    w1, w2, w3 = np.linalg.solve(G - g13 * np.outer(e, e), i)  # sin la línea 1-3
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
        'I12 [A]': g12 * (v1 - v2),
        'I13 [A]': g13 * (v1 - v3),
        'I23 [A]': g23 * (v2 - v3),
        'Plineas [W]': g12 * (v1 - v2) ** 2 + g13 * (v1 - v3) ** 2 + g23 * (v2 - v3) ** 2,
        'v1 sin 1-3 [V]': w1,
        'v2 sin 1-3 [V]': w2,
        'v3 sin 1-3 [V]': w3,
        'I12 sin 1-3 [A]': g12 * (w1 - w2),
        'I23 sin 1-3 [A]': g23 * (w2 - w3),
        'Plineas sin 1-3 [W]': g12 * (w1 - w2) ** 2 + g23 * (w2 - w3) ** 2,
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
