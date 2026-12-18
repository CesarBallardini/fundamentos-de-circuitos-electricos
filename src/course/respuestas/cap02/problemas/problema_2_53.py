"""Problema 2.53 (Alexander y Sadiku, 3.ª ed., sección 2.7): una delta y un triángulo de resistores.

Figura 2.117. a) 20 Ω de a a A; una delta A–P–Q con 30 Ω (A–P), 60 Ω (A–Q) y 10 Ω (P–Q); 40 Ω de P a C, 50 Ω
de Q a C y 80 Ω de C a b: la delta pasa a estrella. b) Un triángulo de resistores de 30 Ω con el vértice a arriba y
b y BR en los vértices de la base; L, R y M son los puntos medios de los lados, unidos entre sí por otros tres de
30 Ω. Se resuelve por nodos, inyectando 1 A en a con b como referencia.
"""

import sys

import numpy as np


def delta_a_estrella(ra, rb, rc):
    """Estrella (R1, R2, R3) equivalente a la delta: R1 = RbRc/(Ra + Rb + Rc), etc. (Ra es el lado opuesto a 1)."""
    suma = ra + rb + rc
    return rb * rc / suma, rc * ra / suma, ra * rb / suma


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


RAMAS_B = [
    ('a', 'L', 30.0), ('L', 'b', 30.0), ('a', 'R', 30.0), ('R', 'BR', 30.0), ('b', 'M', 30.0), ('M', 'BR', 30.0),
    ('L', 'R', 30.0), ('L', 'M', 30.0), ('R', 'M', 30.0),
]  # fmt: skip


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r_A, r_P, r_Q = delta_a_estrella(10.0, 60.0, 30.0)  # Ra = P–Q, Rb = Q–A, Rc = A–P
    r_PQ = 1.0 / (1.0 / (r_P + 40.0) + 1.0 / (r_Q + 50.0))
    return {
        'a) Rab [Ω]': 20.0 + r_A + r_PQ + 80.0,
        'b) Rab [Ω]': req(RAMAS_B, 'a', 'b'),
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
