"""Problema 13.59 (Alexander y Sadiku, 3.ª ed., sección 13.5): potencias con un resistor común a los dos lados.

Fuente vs = 40 cos 1000t V, 10 Ω e ideal 1:4 con los puntos arriba; los bornes inferiores de los dos
devanados van a tierra por 12 Ω; 20 Ω en el secundario. El 12 Ω es común a los dos lados; P = ½|I|²R (pico).
"""

import sys

import numpy as np


def estampas(e):
    """Los términos (fila, columna, valor) que el elemento e suma a la matriz del análisis nodal modificado."""
    nombre, tipo = e[0], e[0][0]
    if tipo == 'Z':
        _, p, q, z = e
        return [(p, p, 1 / z), (q, q, 1 / z), (p, q, -1 / z), (q, p, -1 / z)]
    if tipo == 'V':  # corriente de rama de p hacia q por dentro; fila: V(p) − V(q) = valor
        _, p, q, _ = e
        return [(p, nombre, 1), (q, nombre, -1), (nombre, p, 1), (nombre, q, -1)]
    if tipo == 'T':  # fila: V(d2) − V(u2) − n·(V(d1) − V(u1)) = 0; por el punto del primario entra −n·I
        _, d1, u1, d2, u2, n = e
        pares = ((d2, 1), (u2, -1), (d1, -n), (u1, n))
        return [x for nodo, s in pares for x in ((nodo, nombre, s), (nombre, nodo, s))]
    return []


def red(elementos):
    """Análisis nodal modificado (el de SPICE) de una red de fasores; devuelve (v, i).

    El tipo de cada elemento es la primera letra de su nombre:
    ('Zx', p, q, z): impedancia;
    ('Vx', p, q, valor): fuente de tensión, V(p) − V(q) = valor;
    ('Tx', d1, u1, d2, u2, n): transformador ideal 1:n con los puntos en d1 y d2;
    v[nodo] es la tensión de cada nodo ('0' es la referencia) e i[nombre] la corriente de cada elemento, que entra
    por su primer nodo (en T, la que entra por el punto del secundario).
    """
    nodos = []
    for e in elementos:
        for n in e[1 : 1 + {'T': 4}.get(e[0][0], 2)]:
            if n != '0' and n not in nodos:
                nodos.append(n)
    ramas = [e[0] for e in elementos if e[0][0] in 'VT']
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
    for e in elementos:
        if e[0][0] == 'Z':
            i[e[0]] = (v[e[1]] - v[e[2]]) / e[3]
    return v, i


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    elementos = [
        ('Vs', 's', '0', 40.0),
        ('Z10', 's', 'p', 10.0),
        ('T1', 'p', 'm', 'q', 'm', 4.0),  # puntos arriba
        ('Z12', 'm', '0', 12.0),
        ('Z20', 'q', '0', 20.0),
    ]
    v, i = red(elementos)
    return {
        'P 10 Ω [W]': 0.5 * abs(i['Z10']) ** 2 * 10,
        'P 12 Ω [W]': 0.5 * abs(i['Z12']) ** 2 * 12,
        'P 20 Ω [W]': 0.5 * abs(i['Z20']) ** 2 * 20,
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
