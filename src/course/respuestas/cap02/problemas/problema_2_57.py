"""Problema 2.57 (Alexander y Sadiku, 3.ª ed., sección 2.7): una escalera con lazos cruzados.

Figura 2.121: la fuente de 20 V y 4 Ω (con I) llegan a A; de A a la referencia, una escalera con dos lazos
cruzados: 2 Ω (A–B), 6 Ω (A–C), 1 Ω (B–D), 12 Ω (C–D), 8 Ω (C–E), 2 Ω (D–F), 4 Ω (E–F), 10 Ω (E a la referencia),
3 Ω (F–H) y 5 Ω (H a la referencia). La resistencia desde A se obtiene por nodos, inyectando 1 A; I = 20/Req.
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
    ('A', 'B', 2.0), ('A', 'C', 6.0), ('B', 'D', 1.0), ('C', 'D', 12.0), ('C', 'E', 8.0), ('D', 'F', 2.0),
    ('E', 'F', 4.0), ('E', '0', 10.0), ('F', 'H', 3.0), ('0', 'H', 5.0),
]  # fmt: skip


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Req = 4.0 + req(RAMAS, 'A', '0')
    return {'Req [Ω]': Req, 'I [A]': 20.0 / Req}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
