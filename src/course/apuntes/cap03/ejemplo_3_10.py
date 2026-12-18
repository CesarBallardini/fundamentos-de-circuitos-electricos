"""Ejemplo 3.10 (Alexander y Sadiku, 3.ª ed., sección 3.8, pp. 105–106): tensiones de nodo, como con PSpice.

Circuito de la figura 3.31: fuente de 120 V en el nodo 1, 20 Ω entre 1 y 2, 30 Ω de 2 a tierra, 10 Ω entre 2 y
3, 40 Ω de 3 a tierra y una fuente de 3 A que entra al nodo 3.

Planteo MNA (lo que resuelve SPICE): incógnitas v1, v2, v3 y la corriente iV por la fuente de 120 V, de su
terminal + a su terminal −, por dentro (SPICE la llama i(v1)). La suma de las potencias absorbidas es cero.

Respuesta del libro: V1 = 120 V, V2 = 81.29 V, V3 = 89.032 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1     v2                  v3           iV
    A = np.array([[1/20,  -1/20,              0,           1],   # nodo 1: (v1 − v2)/20 + iV = 0
                  [-1/20, 1/20 + 1/30 + 1/10, -1/10,       0],   # nodo 2
                  [0,     -1/10,              1/10 + 1/40, 0],   # nodo 3: entran 3 A
                  [1,     0,                  0,           0]])  # fuente: v1 = 120
    # fmt: on
    b = np.array([0, 0, 3, 120])
    v1, v2, v3, iV = np.linalg.solve(A, b)
    P = [
        (v1 - v2) ** 2 / 20,
        v2**2 / 30,
        (v2 - v3) ** 2 / 10,
        v3**2 / 40,
        v1 * iV,
        -3 * v3,
    ]  # R 20, 30, 10 y 40 Ω, V 120 V, I 3 A
    suma = round(sum(P), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    return {
        'V1 [V]': v1,
        'V2 [V]': v2,
        'V3 [V]': v3,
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
