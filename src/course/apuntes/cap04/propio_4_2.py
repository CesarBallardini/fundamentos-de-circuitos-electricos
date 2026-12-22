"""Ejemplo propio 4.2 (apuntes del capítulo 4, sección 4.3): dos generadores y la corriente de una línea.

Red de cd: G1 inyecta I1 = 10 A en la barra 1 y G2 inyecta I2 = 5 A en la barra 2; líneas 1-2 de 1 Ω, 1-3 de 2 Ω y
2-3 de 2 Ω; carga de 5 Ω de la barra 3 a la referencia.

Planteo: la matriz nodal no depende de las inyecciones; se resuelve con cada generador solo y con los dos, y las
corrientes de línea salen de las diferencias de tensión (sentidos 1→2, 1→3 y 2→3).

Resultado de los apuntes: i12 = 2 A, i13 = 8 A (6 A por G1 y 2 A por G2), i23 = 7 A; con I1 = 9 A e I2 = 6 A,
i13 = 7.8 A.
"""

import sys

import numpy as np


def resolver():
    """Tensiones de barra, corrientes de línea y la parte de cada generador, con la unidad en la clave."""
    # fmt: off
    G = np.array([[1 + 0.5,  -1,        -0.5],
                  [-1,        1 + 0.5,  -0.5],
                  [-0.5,     -0.5,       0.5 + 0.5 + 0.2]])
    # fmt: on

    def i13(i1, i2):
        v = np.linalg.solve(G, np.array([i1, i2, 0.0]))
        return (v[0] - v[2]) / 2

    v1, v2, v3 = np.linalg.solve(G, np.array([10.0, 5.0, 0.0]))
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
        'i12 [A]': (v1 - v2) / 1,
        'i13 [A]': (v1 - v3) / 2,
        'i23 [A]': (v2 - v3) / 2,
        'i13 por G1 [A]': i13(10.0, 0.0),
        'i13 por G2 [A]': i13(0.0, 5.0),
        'P línea 1-3 [W]': (v1 - v3) ** 2 / 2,
        'i13 redespachada [A]': i13(9.0, 6.0),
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
