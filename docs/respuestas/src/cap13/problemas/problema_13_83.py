"""Problema 13.83 (Alexander y Sadiku, 3.ª ed., sección 13.8): dos transformadores ideales y una fuente controlada.

Fuente de 6∠0° V, 1 Ω, ideal 1:2 (puntos arriba), −j10 Ω (Ix) y 8 Ω a la línea común (Vx); 6 Ω y una
fuente controlada 2Vx (+ del lado del 6 Ω) en serie con el primario de un ideal 2:1 (n = 1/2) con los dos puntos
abajo; el secundario alimenta 4 + j2 Ω (Vo). ω = 1 rad/s.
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
    if tipo == 'E':  # fila: V(p) − V(q) − g·(V(cp) − V(cq)) = 0
        _, p, q, cp, cq, g = e
        return [(p, nombre, 1), (q, nombre, -1), (nombre, p, 1), (nombre, q, -1), (nombre, cp, -g), (nombre, cq, g)]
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
    ('Ex', p, q, cp, cq, g): fuente controlada, V(p) − V(q) = g·(V(cp) − V(cq));
    ('Tx', d1, u1, d2, u2, n): transformador ideal 1:n con los puntos en d1 y d2;
    v[nodo] es la tensión de cada nodo ('0' es la referencia) e i[nombre] la corriente de cada elemento, que entra
    por su primer nodo (en T, la que entra por el punto del secundario).
    """
    nodos = []
    for e in elementos:
        for n in e[1 : 1 + {'E': 4, 'T': 4}.get(e[0][0], 2)]:
            if n != '0' and n not in nodos:
                nodos.append(n)
    ramas = [e[0] for e in elementos if e[0][0] in 'VET']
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


def texto(valor):
    """Cómo se imprime un valor: un complejo como a+bj, sin residuos de redondeo; una lista, separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(x) for x in valor)
    if isinstance(valor, complex):
        tope = 1e-9 * abs(valor)
        valor = complex(*(0.0 if abs(x) <= tope else x for x in (valor.real, valor.imag)))
    return f'{valor:.6g}'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    elementos = [
        ('Vs', 's', '0', 6.0),
        ('Z1', 's', 'p', 1.0),
        ('T1', 'p', '0', 'a', 'g', 2.0),  # puntos arriba
        ('Zc', 'a', 'b', -10j),
        ('Z8', 'b', 'g', 8.0),
        ('Z6', 'b', 'c', 6.0),
        ('Ex', 'c', 'd', 'b', 'g', 2.0),  # 2Vx, con el + del lado del 6 Ω
        ('T2', 'g', 'd', 'h', 'e', 0.5),  # los dos puntos abajo
        ('Z4', 'e', 'f', 4.0),
        ('Zl', 'f', 'h', 2j),
        ('Vg', 'g', '0', 0.0),  # cada lado se refiere a tierra
        ('Vh', 'h', '0', 0.0),
    ]
    v, i = red(elementos)
    return {'Ix [A]': i['Zc'], 'Vx [V]': v['b'] - v['g'], 'Vo [V]': v['e'] - v['h']}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
