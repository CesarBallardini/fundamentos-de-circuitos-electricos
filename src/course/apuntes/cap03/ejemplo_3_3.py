"""Ejemplo 3.3 (Alexander y Sadiku, 3.ª ed., sección 3.3, p. 90): análisis nodal con un supernodo.

Circuito de la figura 3.9: fuente de 2 A que entra al nodo 1, resistores de 2 Ω (nodo 1 a tierra), 10 Ω (entre
los nodos 1 y 2) y 4 Ω (nodo 2 a tierra), fuente de 7 A que sale del nodo 2 hacia tierra y fuente de 2 V entre
los nodos 1 (−) y 2 (+), que forma el supernodo.

Planteo por análisis nodal modificado (MNA), el mismo que plantea SPICE: incógnitas v1, v2 y la corriente iV que
circula por la fuente de 2 V desde su terminal + (nodo 2) hacia su terminal − (nodo 1), por dentro. Sumar las
dos primeras filas elimina iV y da la LCK del supernodo. La suma de las potencias absorbidas es cero.

Respuesta del libro: v1 = −7.333 V, v2 = −5.333 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1          v2          iV
    A = np.array([[1/2 + 1/10, -1/10,      -1],  # nodo 1: v1/2 + (v1 − v2)/10 − iV = 2
                  [-1/10,      1/4 + 1/10, 1],   # nodo 2: v2/4 + (v2 − v1)/10 + iV = −7
                  [-1,         1,          0]])  # fuente: v2 − v1 = 2
    # fmt: on
    b = np.array([2, -7, 2])
    v1, v2, iV = np.linalg.solve(A, b)
    P = [
        v1**2 / 2,
        (v1 - v2) ** 2 / 10,
        v2**2 / 4,
        -2 * v1,
        7 * v2,
        (v2 - v1) * iV,
    ]  # R 2 Ω, R 10 Ω, R 4 Ω, I 2 A, I 7 A, V 2 V
    suma = round(sum(P), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'suma de potencias absorbidas [W]': suma,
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
