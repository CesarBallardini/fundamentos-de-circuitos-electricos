"""Ejemplo 2.10 (Alexander y Sadiku, 3.ª ed., sección 2.6, pp. 48–49): R_ab con dos resistores que se cruzan.

Figura 2.37: de a, 10 Ω hasta c; de c, 1 Ω hasta d; de d, 1 Ω y 5 Ω en serie hasta la línea inferior b. A b llegan
además 3 Ω desde c, 4 Ω desde d, y los dos resistores cruzados (sin conexión en el cruce): 6 Ω desde c y 12 Ω desde
d. Se inyecta 1 A en a, con b como referencia, y se resuelve G·v = i: la tensión de a es R_ab.

Respuesta del libro: R_ab = 11.2 Ω.
"""

import sys

import numpy as np
from scipy import linalg

# Ramas (nodo, nodo, R en Ω); 'b' es la referencia; e es el punto entre los resistores de 1 Ω y 5 Ω.
RAMAS = [('a', 'c', 10.0), ('c', 'd', 1.0), ('d', 'e', 1.0), ('e', 'b', 5.0), ('c', 'b', 3.0), ('d', 'b', 4.0),
         ('c', 'b', 6.0), ('d', 'b', 12.0)]  # fmt: skip


def resolver():
    """Forma la matriz de conductancias, inyecta 1 A en a y devuelve R_ab, con la unidad en la clave."""
    nodos = sorted({n for a, b, _ in RAMAS for n in (a, b)} - {'b'})
    k = {n: j for j, n in enumerate(nodos)}
    G = np.zeros((len(nodos), len(nodos)))
    for a, b, R in RAMAS:
        for p, q in ((a, b), (b, a)):
            if p != 'b':
                G[k[p], k[p]] += 1 / R
                if q != 'b':
                    G[k[p], k[q]] -= 1 / R
    i = np.zeros(len(nodos))
    i[k['a']] = 1.0
    v = linalg.solve(G, i)
    return {'R_ab [Ω]': v[k['a']]}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
