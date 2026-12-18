"""Ejemplo 3.2 (Alexander y Sadiku, 3.ª ed., sección 3.2, pp. 86–88): nodal con una fuente de corriente controlada.

Circuito de la figura 3.5: fuente de 3 A que entra al nodo 1; 2 Ω del nodo 1 al nodo 2 (corriente ix, de 1 a 2);
4 Ω de 1 a 3, 8 Ω de 2 a 3, 4 Ω de 2 a tierra y una fuente controlada 2ix que saca corriente del nodo 3 hacia
tierra.

Planteo: la LCK en los tres nodos, con ix = (v1 − v2)/2, multiplicada y ordenada como en el libro: es la ecuación
matricial (3.2.6), que el libro resuelve con MATLAB por V = A⁻¹B.

Respuesta del libro: v1 = 4.8 V, v2 = 2.4 V, v3 = −2.4 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1  v2  v3
    A = np.array([[3,  -2, -1],  # nodo 1: 3 = (v1 − v3)/4 + (v1 − v2)/2, por 4
                  [-4, 7,  -1],  # nodo 2: (v1 − v2)/2 = (v2 − v3)/8 + v2/4, por 8
                  [2,  -3, 1]])  # nodo 3: (v1 − v3)/4 + (v2 − v3)/8 = 2ix, por 8 y entre 3
    # fmt: on
    b = np.array([12, 0, 0])
    v1, v2, v3 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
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
