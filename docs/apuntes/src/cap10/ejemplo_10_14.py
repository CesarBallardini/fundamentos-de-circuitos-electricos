"""Ejemplo 10.14 (Alexander y Sadiku, 3.ª ed., sección 10.8, pp. 434–436): nodos con una fuente controlada.

Circuito de la figura 10.38 (dado con impedancias): una fuente de 3∠0° A y 1 Ω en paralelo en el nodo
1, del que baja −j1 Ω (tensión Vx = V1); entre los nodos 1 y 2, 2 + j2 Ω en serie, una fuente dependiente 0.2Vx
que va de 1 a 2 y −j2 Ω; del nodo 2 baja −j1 Ω, y j2 + 2 Ω en serie lo unen con una fuente de 18∠30° V a tierra.

El libro lo resuelve con PSpice a ω = 1 rad/s; aquí, las dos ecuaciones nodales.

Respuesta del libro: V1 = 2.708∠−56.74° V, V2 = 6.911∠−80.72° V (errata: V1 = 2.708∠−56.73° V,
V2 = 6.914∠−80.70° V).
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Ya = 1 / (2 + 2j) + 1 / (-2j)  # las dos ramas pasivas entre los nodos 1 y 2
    Yb = 1 / (2 + 2j)  # la rama hacia la fuente de 18∠30° V
    # fmt: off
    #              V1                          V2
    A = np.array([[1 + 1 / (-1j) + Ya + 0.2,   -Ya],                       # nodo 1 (sale 0.2·V1)
                  [-Ya - 0.2,                  Ya + 1 / (-1j) + Yb]])      # nodo 2 (entra 0.2·V1)
    # fmt: on
    V1, V2 = np.linalg.solve(A, np.array([3, cmath.rect(18, math.radians(30)) * Yb]))
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
