"""Ejemplo 13.13 (Alexander y Sadiku, 3.ª ed., sección 13.8, p. 587): tres bobinas acopladas entre dos fuentes.

Figura 13.53, a ω = 12π rad/s: fuentes de 60∠−10° V (izquierda) y 40∠0° V (derecha); arriba, 70 Ω y 2 H
(i2 hacia la derecha); en el medio, 100 Ω y la bobina L1 de 3 H (punto a la derecha) hasta el nodo central, y de
allí L2 de 3 H (punto a la izquierda) hasta la fuente de la derecha; del nodo central baja L3 de 4 H (punto abajo)
con 270 µF. Mutuas: 1 H (L1-L2), 1.5 H (L1-L3) y 2 H (L2-L3). i1 e i3 salen por el + de cada fuente.

Respuesta del libro: I2 = 0.2114∠−75.75° A (con la errata del ángulo de i2(t) corregida). El libro da
I1 = 0.4654∠−70.25° A e I3 = 0.1095∠17.15° A, que no se obtienen de la figura 13.53: aquí, los de la figura.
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
    omega = 12 * math.pi
    elementos = [
        ('V1', 'a', '0', cmath.rect(60, math.radians(-10))),
        ('Z70', 'a', 't', 70.0),
        ('Z2H', 't', 'b', 1j * omega * 2),
        ('V2', 'b', '0', 40.0),
        ('Z100', 'a', 'm', 100.0),
        ('L1', 'c', 'm', 1j * omega * 3),  # punto a la derecha (c)
        ('L2', 'c', 'b', 1j * omega * 3),  # punto a la izquierda (c)
        ('L3', 'd', 'c', 1j * omega * 4),  # punto abajo (d)
        ('Zc', 'd', '0', 1 / (1j * omega * 270e-6)),
        ('K12', 'L1', 'L2', 1j * omega * 1),
        ('K13', 'L1', 'L3', 1j * omega * 1.5),
        ('K23', 'L2', 'L3', 1j * omega * 2),
    ]
    v, i = red(elementos)
    return {'I1 [A]': -i['V1'], 'I2 [A]': i['Z70'], 'I3 [A]': -i['V2']}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
