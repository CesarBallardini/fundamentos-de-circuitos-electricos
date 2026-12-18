"""Problema 13.26 (Alexander y Sadiku, 3.ª ed., sección 13.3): corriente del secundario según el punto.

Fuente de 4∠60° A en paralelo con 50 Ω, −j30 Ω y una bobina de j20 Ω a tierra con el punto arriba,
acoplada (k = 0.601, jωM = j17 Ω) con una de j40 Ω cargada con 10 Ω (Io). Con el punto del secundario arriba, Io
sale por él; al pasarlo abajo, la tensión inducida cambia de signo e Io también (la reflejada no cambia).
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
    ('Zx', p, q, z): impedancia;
    ('Ix', p, q, valor): fuente de corriente cuya corriente va de p hacia q por dentro;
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
        if e[0][0] == 'I':  # su corriente va de p hacia q por dentro
            for n, s in ((e[1], -1), (e[2], 1)):
                if n != '0':
                    b[k[n]] += s * e[3]
    x = np.linalg.solve(A, b)
    v = {n: complex(x[k[n]]) for n in nodos} | {'0': 0j}
    i = {r: complex(x[k[r]]) for r in ramas}
    for e in elementos:
        if e[0][0] == 'Z':
            i[e[0]] = (v[e[1]] - v[e[2]]) / e[3]
        if e[0][0] == 'I':
            i[e[0]] = complex(e[3])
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
    Zm = 0.601 * math.sqrt(20 * 40) * 1j
    Io = {}
    for caso, secundaria in (('arriba', ('L2', 'c', 'g', 40j)), ('abajo', ('L2', 'g', 'c', 40j))):
        elementos = [
            ('Is', '0', 'a', cmath.rect(4, math.radians(60))),
            ('Z50', 'a', '0', 50.0),
            ('Zc', 'a', 'b', -30j),
            ('L1', 'b', '0', 20j),  # punto arriba
            secundaria,  # punto arriba (c) o abajo (g)
            ('K12', 'L1', 'L2', Zm),
            ('Z10', 'c', 'g', 10.0),
            ('Vg', 'g', '0', 0.0),  # el secundario se refiere a tierra
        ]
        v, i = red(elementos)
        Io[caso] = i['Z10']
    return {'Io [A]': Io['arriba'], 'Io, punto abajo [A]': Io['abajo']}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
