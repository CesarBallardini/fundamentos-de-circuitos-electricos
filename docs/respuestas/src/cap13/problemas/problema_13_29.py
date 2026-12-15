"""Problema 13.29 (Alexander y Sadiku, 3.ª ed., sección 13.3): coeficiente de acoplamiento para una potencia dada.

Fuente de 165 cos 1000t V, 10 Ω, bobina de 30 mH (punto arriba) con coeficiente k con una de 50 mH (punto
arriba) cargada con 20 Ω; el resistor de 10 Ω debe disipar 320 W. ½|I1|²·10 = 320 W da |I1| = 8 A y |Zent| = 165/8;
con Zent = 10 + j30 + ω²M²/(20 + j50) = 10 + j30 + y(20 − j50), y = ω²M²/2900, queda la cuadrática
2900y² − 2600y + 1000 − (165/8)² = 0, con dos raíces. Para cada k: w = ½L1i1² + ½L2i2² + Mi1i2 en t = 1.5 s (pico).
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
    omega, L1, L2 = 1000.0, 30e-3, 50e-3
    a, b, c = 2900.0, -2600.0, 1000.0 - (165 / 8) ** 2
    raiz = math.sqrt(b * b - 4 * a * c)
    ks, ws = [], []
    for y in ((-b - raiz) / (2 * a), (-b + raiz) / (2 * a)):
        M = math.sqrt(2900 * y) / omega
        elementos = [
            ('Vs', 's', '0', 165.0),
            ('Z10', 's', 'p', 10.0),
            ('L1', 'p', '0', 1j * omega * L1),  # punto arriba
            ('L2', 'q', 'g', 1j * omega * L2),  # punto arriba
            ('K12', 'L1', 'L2', 1j * omega * M),
            ('Z20', 'q', 'g', 20.0),
            ('Vg', 'g', '0', 0.0),  # el secundario se refiere a tierra
        ]
        v, i = red(elementos)
        t = 1.5
        i1 = (i['L1'] * complex(math.cos(omega * t), math.sin(omega * t))).real
        i2 = (i['L2'] * complex(math.cos(omega * t), math.sin(omega * t))).real
        ks.append(M / math.sqrt(L1 * L2))
        ws.append(0.5 * L1 * i1**2 + 0.5 * L2 * i2**2 + M * i1 * i2)
    return {'k': ks, 'w(1.5 s) [J]': ws}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
