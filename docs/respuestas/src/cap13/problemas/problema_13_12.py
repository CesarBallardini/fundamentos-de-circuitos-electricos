"""Problema 13.12 (Alexander y Sadiku, 3.ª ed., sección 13.2): inductancia equivalente con un secundario cerrado.

Una bobina de 2 H en serie con una de 6 H, acoplada (M = 4 H) con una de 8 H cerrada sobre otra de 10 H.
Con la impedancia reflejada, Leq = 2 + 6 − M²/(8 + 10); el resultado no depende de los puntos (M al cuadrado). El
programa lo calcula también aplicando 1 V a ω = 1 rad/s a la red, con el secundario aislado.
"""

import sys

import numpy as np


def estampas(e):
    """Los términos (fila, columna, valor) que el elemento e suma a la matriz del análisis nodal modificado."""
    nombre, tipo = e[0], e[0][0]
    if tipo in 'VL':  # corriente de rama de p hacia q por dentro; fila: V(p) − V(q) [− jωL·I] = …
        _, p, q, valor = e
        rama = [(p, nombre, 1), (q, nombre, -1), (nombre, p, 1), (nombre, q, -1)]
        return rama + ([(nombre, nombre, -valor)] if tipo == 'L' else [])
    if tipo == 'K':  # la mutua entra en las filas de las dos bobinas
        _, la, lb, zm = e
        return [(la, lb, -zm), (lb, la, -zm)]
    return []


def red(elementos):
    """Análisis nodal modificado (el de SPICE) de una red de fasores; devuelve (v, i).

    El tipo de cada elemento es la primera letra de su nombre:
    ('Vx', p, q, valor): fuente de tensión, V(p) − V(q) = valor;
    ('Lx', punto, otro, jωL): bobina; su tensión es jωL·I más la mutua de cada K;
    ('Kx', 'La', 'Lb', jωM): inductancia mutua entre dos bobinas;
    v[nodo] es la tensión de cada nodo ('0' es la referencia) e i[nombre] la corriente de cada elemento, que entra
    por su primer nodo.
    """
    nodos = []
    for e in elementos:
        for n in e[1 : 1 + {'K': 0}.get(e[0][0], 2)]:
            if n != '0' and n not in nodos:
                nodos.append(n)
    ramas = [e[0] for e in elementos if e[0][0] in 'VL']
    k = {x: j for j, x in enumerate(nodos + ramas)}
    A = np.zeros((len(k), len(k)), dtype=complex)
    b = np.zeros(len(k), dtype=complex)
    for e in elementos:
        for fila, columna, valor in estampas(e):
            if fila != '0' and columna != '0':
                A[k[fila], k[columna]] += valor
        if e[0][0] == 'V':
            b[k[e[0]]] = e[3]
    x = np.linalg.solve(A, b)
    v = {n: complex(x[k[n]]) for n in nodos} | {'0': 0j}
    i = {r: complex(x[k[r]]) for r in ramas}
    return v, i


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    # Por la impedancia reflejada: Leq = 2 + 6 − 4²/(8 + 10).
    elementos = [
        ('L0', 'p', 'a', 2j),
        ('L1', 'a', '0', 6j),
        ('L2', 'g', 'c', 8j),
        ('K12', 'L1', 'L2', 4j),
        ('L3', 'c', 'g', 10j),
        ('Vg', 'g', '0', 0.0),  # el secundario se refiere a tierra: no hay otra unión entre los lados
        ('Vp', 'p', '0', 1.0),  # 1 V de prueba a ω = 1: Z = jLeq
    ]
    v, i = red(elementos)
    Leq = (-1 / i['Vp']).imag
    return {'Leq [H]': Leq}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
