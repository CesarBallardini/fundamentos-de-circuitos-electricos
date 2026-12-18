"""Problema 19.94 (Alexander y Sadiku, 3.ª ed., sección 19.9): dos etapas iguales en cascada.

Dos etapas iguales con [h] = [200 Ω, 0; 100, 10⁻⁶ S] en cascada y carga de 4 kΩ. La matriz de transmisión de cada etapa
es [−Δh, −h11; −h22, −1]/h21 (tabla 19.1); la total, su cuadrado; con la carga, Av = V2/V1 y Zent = V1/I1.
"""

import sys

import numpy as np


def ecuaciones_h(h):
    """Las dos ecuaciones de una red h como filas de coeficientes de (V1, I1, V2, I2), igualadas a 0."""
    return [[1, -h[0][0], -h[0][1], 0], [0, -h[1][0], -h[1][1], 1]]


def cargada(red, vs, zs, zl):
    """(V1, I1, V2, I2) de la red con la fuente vs y zs en el puerto 1 y la carga zl en el puerto 2."""
    return np.linalg.solve([*red, [1, zs, 0, 0], [0, 0, 1, zl]], [0, 0, vs, 0])


def zsal(red, zs):
    """Impedancia vista desde el puerto 2 con la fuente anulada (zs en el puerto 1): V2 con 1 A en el puerto 2."""
    return np.linalg.solve([*red, [1, zs, 0, 0], [0, 0, 0, 1]], [0, 0, 0, 1])[2]


def t_de_h(h):
    """Matriz de transmisión de una red h (tabla 19.1): [−Δh, −h11; −h22, −1]/h21."""
    return np.array([[-np.linalg.det(h), -h[0, 0]], [-h[1, 1], -1]]) / h[1, 0]


def ecuaciones_t(t):
    """Las dos ecuaciones de transmisión, V1 = A·V2 − B·I2 e I1 = C·V2 − D·I2, como filas de (V1, I1, V2, I2)."""
    return [[1, 0, -t[0, 0], t[0, 1]], [0, 1, -t[1, 0], t[1, 1]]]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    T = t_de_h(np.array([[200, 0], [100, 1e-6]]))
    V1, I1, V2, I2 = cargada(ecuaciones_t(T @ T), 1.0, 0.0, 4e3)  # las dos etapas en cascada
    return {
        'Av': float(V2 / V1),
        'Zent [Ω]': float(V1 / I1),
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
