"""Ejemplo 3.4 (Alexander y Sadiku, 3.ª ed., sección 3.3, pp. 91–92): dos supernodos y una fuente controlada.

Circuito de la figura 3.12: fuente de 20 V entre los nodos 1 (+) y 2; fuente controlada 3vx entre los nodos 3 (+)
y 4, con vx = v1 − v4 la tensión del resistor de 3 Ω que une los nodos 1 y 4; 6 Ω entre los nodos 2 y 3; fuente
de 10 A que entra al nodo 2; 2 Ω del nodo 1, 4 Ω del nodo 3 y 1 Ω del nodo 4 a tierra.

Planteo del libro: la LCK en los supernodos 1-2 y 3-4 (corrientes que salen) y las dos restricciones de las
fuentes, v1 − v2 = 20 y v3 − v4 = 3(v1 − v4).

Respuesta del libro: v1 = 26.67 V, v2 = 6.667 V, v3 = 173.33 V, v4 = −46.67 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1         v2    v3         v4
    A = np.array([[1/2 + 1/3, 1/6,  -1/6,      -1/3],     # supernodo 1-2: v1/2 + (v1 − v4)/3 + (v2 − v3)/6 = 10
                  [-1/3,      -1/6, 1/6 + 1/4, 1 + 1/3],  # supernodo 3-4: (v3 − v2)/6 + v3/4 + v4 + (v4 − v1)/3 = 0
                  [1,         -1,   0,         0],        # fuente de 20 V: v1 − v2 = 20
                  [-3,        0,    1,         -1 + 3]])  # fuente controlada: v3 − v4 = 3(v1 − v4)
    # fmt: on
    b = np.array([10, 0, 20, 0])
    v1, v2, v3, v4 = np.linalg.solve(A, b)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
        'v4 [V]': v4,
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
