"""Problema 2.52 (Alexander y Sadiku, 3.ª ed., sección 2.7): una red de resistores de 1 Ω.

Figura 2.116: una red de resistores de 1 Ω entre los terminales t1 y t2, con nodos A, C, D, E, F y G:
t1–A; A–C y A–D; C–D (diagonal); C–E; D–E; D–F; E–F (diagonal); E–G; F–G; F–t2. Sin reducción serie-paralelo a la
vista, se inyecta 1 A en t1 con t2 como referencia y se resuelve G·v = i.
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


RAMAS = [
    ('t1', 'A', 1.0), ('A', 'C', 1.0), ('A', 'D', 1.0), ('C', 'D', 1.0), ('C', 'E', 1.0), ('D', 'E', 1.0),
    ('D', 'F', 1.0), ('E', 'F', 1.0), ('E', 'G', 1.0), ('F', 'G', 1.0), ('t2', 'F', 1.0),
]  # fmt: skip


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Req [Ω]': req(RAMAS, 't1', 't2')}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
