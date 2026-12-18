"""Problema 13.73 (Alexander y Sadiku, 3.ª ed., sección 13.7): banco Δ-Y con una carga en estrella.

Los primarios, en delta, reciben 450∠0°, 450∠−120° y 450∠120° V (tensiones de fase eficaces de la fuente);
tres transformadores 3:1 (n = 1/3) con los secundarios en estrella alimentan una carga en estrella de 8 − j6 Ω por
fase. La figura no tiene puntos: se toma la polaridad que da un sistema equilibrado. I2 es la corriente que sale de
la fuente 2 y Ic la de la fase c de la carga; P = Σ|I|²·8.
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
    n, Zy = 1 / 3, 8 - 6j
    elementos = [
        ('V1', 'l1', '0', cmath.rect(450, 0)),
        ('V2', 'l2', '0', cmath.rect(450, math.radians(-120))),
        ('V3', 'l3', '0', cmath.rect(450, math.radians(120))),
        ('Ta', 'l1', 'l2', 'A', 'N', n),  # primarios en delta, secundarios en estrella (neutro N)
        ('Tb', 'l2', 'l3', 'B', 'N', n),
        ('Tc', 'l3', 'l1', 'C', 'N', n),
        ('ZA', 'A', '0', Zy),
        ('ZB', 'B', '0', Zy),
        ('ZC', 'C', '0', Zy),
    ]
    v, i = red(elementos)
    P = sum(abs(i[z]) ** 2 * Zy.real for z in ('ZA', 'ZB', 'ZC'))
    return {'conexión': 'Δ-Y', 'I2 [A]': -i['V2'], 'Ic [A]': i['ZC'], 'P carga [W]': P}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
