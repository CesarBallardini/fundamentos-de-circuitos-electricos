"""Problema 2.76 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un divisor de ocho salidas.

Figura 2.136: un divisor de ocho salidas, un nivel de bifurcación más que el del problema 2.75, todo de 1 Ω.
Los puentes simétricos anidados valen 1 Ω vistos desde su entrada, así que Rab = 1 + 1. Aquí se resuelve por nodos,
inyectando 1 A en a con b como referencia.
"""

import sys

import numpy as np


def req(ramas, a, referencia):
    """Resistencia entre a y la referencia: la tensión de a con 1 A inyectado en a (análisis nodal, G·v = i)."""
    nodos = sorted({n for p, q, _ in ramas for n in (p, q)} - {referencia})
    k = {n: j for j, n in enumerate(nodos)}
    G = np.zeros((len(nodos), len(nodos)))
    for p, q, r in ramas:
        for x, y in ((p, q), (q, p)):
            if x != referencia:
                G[k[x], k[x]] += 1 / r
                if y != referencia:
                    G[k[x], k[y]] -= 1 / r
    i = np.zeros(len(nodos))
    i[k[a]] = 1.0
    return float(np.linalg.solve(G, i)[k[a]])


def ramas_divisor(niveles):
    """Ramas (nodo, nodo, R) del divisor: niveles = 1 para la figura 2.135 y 2 para la 2.136, todo de 1 Ω.

    Cada nivel abre un nodo en dos con resistores de 1 Ω unidos entre sí por otro de 1 Ω; al final, cada salida
    entra a un puente de cuatro resistores de 1 Ω con uno central, cuyo extremo derecho es el terminal b.
    """
    ramas = [('a', 'n', 1.0)]
    hojas = ['n']
    for k in range(niveles):
        nuevas = []
        for h in hojas:
            p, q = f'{h}{k}p', f'{h}{k}q'
            ramas += [(h, p, 1.0), (h, q, 1.0), (p, q, 1.0)]
            nuevas += [p, q]
        hojas = nuevas
    for h in hojas:
        s, i = f'{h}s', f'{h}i'
        ramas += [(h, s, 1.0), (h, i, 1.0), (s, i, 1.0), (s, 'b', 1.0), (i, 'b', 1.0)]
    return ramas


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Rab [Ω]': req(ramas_divisor(2), 'a', 'b')}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
