"""Problema 13.23 (Alexander y Sadiku, 3.ª ed., sección 13.3): corrientes y energía en un instante.

Fuente de 12 cos 10t V, bobina de 0.5 H (punto a la izquierda) hasta un nodo m con 25 mF a tierra; de m
sale una de 1 H (punto a la izquierda, M = 0.2 H) y 5 Ω a tierra. A ω = 10: j5, −j4, j10 y jωM = j2 Ω (fasores de
pico). i1 e i2 entran por los puntos: w = ½(0.5)i1² + ½(1)i2² + 0.2i1i2 en t = 15 ms.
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


def numero(x):
    """Número con 4 cifras significativas, como lo escribe la página de respuestas."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def senoide(x, omega):
    """Texto KaTeX de la función del tiempo del fasor x: A cos(ωt + φ), con A y φ (en grados) de x."""
    fase = math.degrees(cmath.phase(x))
    fase = round(180.0 if fase <= -180.0 + 1e-9 else fase, 10)
    argumento = f'{numero(omega)}t'
    if abs(fase) > 1e-9:
        argumento += f' {"-" if fase < 0 else "+"} {numero(abs(fase))}^\\circ'
    return f'${numero(abs(x))}\\cos({argumento})$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    omega = 10.0
    elementos = [
        ('Vs', 's', '0', 12.0),
        ('L1', 's', 'm', 1j * omega * 0.5),  # punto a la izquierda (s)
        ('Zc', 'm', '0', 1 / (1j * omega * 25e-3)),
        ('L2', 'm', 'n', 1j * omega * 1),  # punto a la izquierda (m)
        ('K12', 'L1', 'L2', 1j * omega * 0.2),
        ('Z5', 'n', '0', 5.0),
    ]
    v, i = red(elementos)
    I1, I2 = i['L1'], i['L2']
    t = 15e-3
    i1 = (I1 * complex(math.cos(omega * t), math.sin(omega * t))).real  # fasor de pico
    i2 = (I2 * complex(math.cos(omega * t), math.sin(omega * t))).real
    w = 0.5 * 0.5 * i1**2 + 0.5 * 1 * i2**2 + 0.2 * i1 * i2
    return {'i1(t) [A]': senoide(I1, omega), 'i2(t) [A]': senoide(I2, omega), 'w(15 ms) [J]': w}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
