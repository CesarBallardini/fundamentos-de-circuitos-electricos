"""Problema 13.14 (Alexander y Sadiku, 3.ª ed., sección 13.2): equivalente de Thevenin con bobinas acopladas.

Fuente de 10∠90° V, 5 Ω y una bobina de j6 Ω (punto a la izquierda) hasta el borne a; de a sale otra de
j8 Ω (punto a la derecha, mutua j2 Ω) y luego −j3 Ω hasta un nodo con 2 Ω a tierra y una fuente de 4∠0° A que
inyecta en él. VTh es la tensión de a con a abierto; ZTh = VTh/Icc, con Icc la corriente de a a tierra con a en
cortocircuito.
"""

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
    elementos = [
        ('Vs', 's', '0', 10j),
        ('Z5', 's', 'p', 5.0),
        ('L1', 'p', 'a', 6j),  # punto a la izquierda (p)
        ('L2', 'q', 'a', 8j),  # punto a la derecha (q)
        ('K12', 'L1', 'L2', 2j),
        ('Zc', 'q', 'r', -3j),
        ('Z2', 'r', '0', 2.0),
        ('Is', '0', 'r', 4.0),
    ]
    v, i = red(elementos)
    VTh = v['a']
    v, i = red([*elementos, ('Vcc', 'a', '0', 0.0)])  # a en cortocircuito
    return {'VTh [V]': VTh, 'ZTh [Ω]': VTh / i['Vcc']}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
