"""Problema 13.20 (Alexander y Sadiku, 3.ª ed., sección 13.3): corrientes y energía de dos bobinas acopladas.

Una fuente de 3∠90° A en paralelo con 4 Ω alimenta una bobina de j10 Ω (punto a la izquierda) hasta un
nodo b, del que baja −j5 Ω a tierra (I3) y sale otra bobina de j10 Ω (punto a la izquierda), 8 Ω y una fuente de
20∠0° V; la mutua es j5 Ω. A ω = 1000 rad/s, L1 = L2 = 10 mH y M = 5 mH. I1 e I2 entran por los puntos, así que la
energía es w = ½L1i1² + ½L2i2² + Mi1i2. Los fasores de las fuentes son eficaces (sin rótulo, desde la sección
11.4): i(t) = √2·Re(I·e^(jωt)), en t = 2 ms.
"""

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
    omega = 1000.0
    elementos = [
        ('Is', '0', 'a', 3j),
        ('Z4', 'a', '0', 4.0),
        ('L1', 'a', 'b', 10j),  # punto a la izquierda (a)
        ('Zc', 'b', '0', -5j),
        ('L2', 'b', 'c', 10j),  # punto a la izquierda (b)
        ('K12', 'L1', 'L2', 5j),
        ('Z8', 'c', 'd', 8.0),
        ('Vs', 'd', '0', 20.0),
    ]
    v, i = red(elementos)
    I1, I2, I3 = i['L1'], i['L2'], i['Zc']
    L, M, t = 10e-3, 5e-3, 2e-3
    i1 = math.sqrt(2) * (I1 * complex(math.cos(omega * t), math.sin(omega * t))).real  # fasor eficaz: pico √2·|I|
    i2 = math.sqrt(2) * (I2 * complex(math.cos(omega * t), math.sin(omega * t))).real
    w = 0.5 * L * i1**2 + 0.5 * L * i2**2 + M * i1 * i2
    return {'I1 [A]': I1, 'I2 [A]': I2, 'I3 [A]': I3, 'w(2 ms) [J]': w}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
