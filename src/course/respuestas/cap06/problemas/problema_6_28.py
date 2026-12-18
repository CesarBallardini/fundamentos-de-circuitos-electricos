"""Problema 6.28 (Alexander y Sadiku, 3.ª ed., sección 6.3): un puente de capacitores.

Figura 6.60 (en µF), terminales T y B: T–L 40, L–B 10, T–R 50, R–B 20 y L–R 30. El puente no está equilibrado
(40/10 ≠ 50/20) y no se reduce en serie-paralelo: se resuelve por análisis nodal, con los capacitores como
admitancias proporcionales a C.
"""

import sys

import numpy as np


def red(ramas, a, b):
    """Capacitancia equivalente entre a y b de una red de capacitores (n1, n2, C), por análisis nodal.

    Los capacitores son admitancias jωC: el factor jω se cancela. Se inyecta una unidad en a, b es la referencia,
    y la capacitancia equivalente es la inversa del «potencial» que toma a.
    """
    nodos = sorted({n for r in ramas for n in r[:2]} - {b})
    k = {n: i for i, n in enumerate(nodos)}
    matriz = np.zeros((len(nodos), len(nodos)))
    for n1, n2, c in ramas:
        for x, y in ((n1, n2), (n2, n1)):
            if x in k:
                matriz[k[x], k[x]] += c
                if y in k:
                    matriz[k[x], k[y]] -= c
    inyeccion = np.zeros(len(nodos))
    inyeccion[k[a]] = 1.0
    return float(1.0 / np.linalg.solve(matriz, inyeccion)[k[a]])


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ramas = [('T', 'L', 40.0), ('L', 'B', 10.0), ('T', 'R', 50.0), ('R', 'B', 20.0), ('L', 'R', 30.0)]  # µF
    return {'Ceq [µF]': red(ramas, 'T', 'B')}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
