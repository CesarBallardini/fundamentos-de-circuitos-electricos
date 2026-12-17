"""Ejemplo 2.9 (Alexander y Sadiku, 3.ª ed., sección 2.6, pp. 47–48): resistencia equivalente de una red.

Figura 2.34, con nombres propios para los nodos: t es el terminal superior y la referencia 0 el inferior. De t, 4 Ω
hasta x; de x, 1 Ω hasta la esquina c y 5 Ω de c a y; de x, 2 Ω hasta z; de z a y, 6 Ω y 3 Ω; de y, 8 Ω al
terminal inferior. En lugar de reducir serie-paralelo, como el libro, se inyecta 1 A en t y se resuelven las
tensiones de nodo, G·v = i: la tensión de t, en volts, es la resistencia equivalente en ohms.

Respuesta del libro: R_eq = 14.4 Ω.
"""

import sys

import numpy as np
from scipy import linalg

# Ramas (nodo, nodo, R en Ω); '0' es la referencia.
RAMAS = [('t', 'x', 4.0), ('x', 'c', 1.0), ('c', 'y', 5.0), ('x', 'z', 2.0), ('z', 'y', 6.0), ('z', 'y', 3.0),
         ('y', '0', 8.0)]  # fmt: skip


def resolver():
    """Forma la matriz de conductancias, inyecta 1 A en t y devuelve R_eq, con la unidad en la clave."""
    nodos = sorted({n for a, b, _ in RAMAS for n in (a, b)} - {'0'})
    k = {n: j for j, n in enumerate(nodos)}
    G = np.zeros((len(nodos), len(nodos)))
    for a, b, R in RAMAS:
        for p, q in ((a, b), (b, a)):
            if p != '0':
                G[k[p], k[p]] += 1 / R
                if q != '0':
                    G[k[p], k[q]] -= 1 / R
    i = np.zeros(len(nodos))
    i[k['t']] = 1.0  # 1 A que entra por t y sale por la referencia
    v = linalg.solve(G, i)
    return {'R_eq [Ω]': v[k['t']]}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
