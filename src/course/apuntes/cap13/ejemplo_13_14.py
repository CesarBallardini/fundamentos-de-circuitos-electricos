"""Ejemplo 13.14 (Alexander y Sadiku, 3.ª ed., sección 13.8, p. 589): un ideal con los bornes inferiores unidos.

Figura 13.56: 120∠30° V, 80 Ω y −j40 Ω hasta un ideal 4:1 (n = 1/4; punto del primario arriba, del
secundario abajo); los bornes inferiores de los dos devanados están unidos y van a tierra por 20 Ω; el secundario
alimenta 6 Ω y j10 Ω. V1 y V2 tienen el + arriba: V2 = −V1/4.

Respuesta del libro: con lazos, V1 = 91.1∠37.81° V y V2 = 22.78∠−142.19° V (el PSpice del libro, con k = 0.99999,
da V1 = 91.12∠37.92° V).
"""

import cmath
import math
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
        ('Vs', 's', '0', cmath.rect(120, math.radians(30))),
        ('Z80', 's', 'x', 80.0),
        ('Zc', 'x', 'q', -40j),
        ('T1', 'q', 'm', 'm', 'r', 0.25),  # punto del primario arriba (q), del secundario abajo (m)
        ('Z20', 'm', '0', 20.0),
        ('Z6', 'r', 'y', 6.0),
        ('Zl', 'y', '0', 10j),
    ]
    v, i = red(elementos)
    return {'V1 [V]': v['q'] - v['m'], 'V2 [V]': v['r'] - v['m']}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
