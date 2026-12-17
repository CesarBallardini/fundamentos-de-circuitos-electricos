"""Ejemplo 1.7 (Alexander y Sadiku, 3.ª ed., sección 1.6, pp. 16–17): potencia de cada elemento de un circuito.

Circuito de la figura 1.15: fuente de 20 V (elemento 1, nodo a), elemento 2 entre los nodos a y b (12 V con 5 A),
elemento 3 del nodo b a tierra (8 V con 6 A) y una fuente de corriente controlada por corriente (elemento 4) que
hace circular 0.2·I de tierra al nodo b, con I la corriente del elemento 2.

El libro da los elementos 2 y 3 sólo por su tensión y su corriente. Para tener un circuito que se pueda resolver,
cada uno se modela con el resistor que fija ese punto de trabajo, R = v/i: R2 = 12/5 = 2.4 Ω y R3 = 8/6 = 4/3 Ω.

Planteo por análisis nodal modificado (MNA), el mismo que plantea SPICE: incógnitas va, vb, la corriente de control I
(de a a b por R2) y la corriente iV de la fuente de 20 V (de + a −, por dentro). La potencia absorbida por cada
elemento se obtiene con la convención pasiva, y su suma es cero: la potencia se conserva.

Respuesta del libro: p1 = −100 W, p2 = 60 W, p3 = 48 W, p4 = −8 W.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema MNA A·x = b, lo resuelve y devuelve las potencias, con la unidad en la clave."""
    R2 = 12 / 5  # Ω
    R3 = 8 / 6  # Ω
    # fmt: off
    #              va    vb      I        iV
    A = np.array([[0.0,  0.0,    1.0,     1.0],   # nodo a: I + iV = 0
                  [0.0,  1/R3,  -1 - 0.2, 0.0],   # nodo b: vb/R3 − I − 0.2·I = 0
                  [1.0, -1.0,   -R2,      0.0],   # elemento 2: va − vb = R2·I
                  [1.0,  0.0,    0.0,     0.0]])  # fuente: va = 20
    # fmt: on
    b = np.array([0.0, 0.0, 0.0, 20.0])
    va, vb, i_c, i_v = linalg.solve(A, b)
    potencias = [
        va * i_v,  # fuente de 20 V: iV entra por su terminal +
        (va - vb) * i_c,  # elemento 2
        vb**2 / R3,  # elemento 3
        vb * (-0.2 * i_c),  # fuente 0.2I: la corriente sale por su terminal de arriba (b)
    ]
    suma = round(sum(potencias), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    p1, p2, p3, p4 = potencias
    return {'p1 [W]': p1, 'p2 [W]': p2, 'p3 [W]': p3, 'p4 [W]': p4, 'suma de potencias absorbidas [W]': suma}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
