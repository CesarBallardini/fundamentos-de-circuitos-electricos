"""Problema 13.81 (Alexander y Sadiku, 3.ª ed., sección 13.8): bobinas acopladas a 100 Hz.

Fuente de 120∠0° V a 100 Hz, 70 Ω, 50 µF y una bobina de 8 H a tierra (punto arriba). Del otro lado, sin
conexión con el primario, una bobina de 4 H (punto abajo) y una de 2 H (punto arriba), unidas en el nodo m de sus
puntos; 100 Ω, una bobina de 3 H, 200 Ω desde m y 60 µF cierran el circuito. Mutuas: 2 H entre 8 H y 4 H, 1 H entre
8 H y 2 H; la figura no da mutua entre 4 H y 2 H (se toma nula). I2 recorre el 100 Ω hacia la derecha e I3 baja
por el capacitor de 60 µF.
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
    omega = 2 * math.pi * 100
    elementos = [
        ('Vs', 's', '0', 120.0),
        ('Z70', 's', 'p', 70.0),
        ('Zc1', 'p', 'q', 1 / (1j * omega * 50e-6)),
        ('L8', 'q', '0', 1j * omega * 8),  # punto arriba
        ('L4', 'm', 'r', 1j * omega * 4),  # punto abajo (m)
        ('L2', 'm', 'g', 1j * omega * 2),  # punto arriba (m)
        ('K84', 'L8', 'L4', 1j * omega * 2),
        ('K82', 'L8', 'L2', 1j * omega * 1),
        ('Z100', 'r', 't', 100.0),
        ('Z3', 't', 'u', 1j * omega * 3),
        ('Z200', 'm', 'u', 200.0),
        ('Zc2', 'u', 'g', 1 / (1j * omega * 60e-6)),
        ('Vg', 'g', '0', 0.0),  # el secundario se refiere a tierra
    ]
    v, i = red(elementos)
    return {'I1 [A]': i['Z70'], 'I2 [A]': i['Z100'], 'I3 [A]': i['Zc2']}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
