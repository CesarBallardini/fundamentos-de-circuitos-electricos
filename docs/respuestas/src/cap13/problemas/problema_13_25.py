"""Problema 13.25 (Alexander y Sadiku, 3.ª ed., sección 13.3): impedancia de entrada y corriente de la fuente.

Fuente de 12 sen 2t V y 4 Ω hasta el borne a. De a a tierra (b) hay dos ramas: 0.5 F en serie con 2 Ω, y
1 Ω en serie con una bobina de 1 H (punto arriba) acoplada (k = 0.5) con otra de 1 H (punto arriba) que se cierra
sobre 3 Ω y 2 H. A ω = 2: −j1, j2, j2, j4 y jωM = j1 Ω; Zab se calcula aplicando 1 V entre a y b, e Io = Vs/(4 +
Zab) con Vs = 12∠−90° (pico).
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
    omega = 2.0
    carga = [
        ('Zc', 'a', 'x', 1 / (1j * omega * 0.5)),
        ('Z2', 'x', '0', 2.0),
        ('Z1', 'a', 'p', 1.0),
        ('L1', 'p', '0', 1j * omega * 1),  # punto arriba
        ('L2', 'q', 'g', 1j * omega * 1),  # punto arriba
        ('K12', 'L1', 'L2', 1j * omega * 0.5),
        ('Z3', 'q', 'r', 3.0),
        ('L3', 'r', 'g', 1j * omega * 2),
        ('Vg', 'g', '0', 0.0),  # el secundario se refiere a tierra: no hay otra unión entre los lados
    ]
    v, i = red([*carga, ('Vt', 'a', '0', 1.0)])  # 1 V de prueba entre a y b
    Zab = -1 / i['Vt']
    v, i = red([*carga, ('Vs', 's', '0', cmath.rect(12, math.radians(-90))), ('Z4', 's', 'a', 4.0)])
    Io = i['Z4']
    return {'Zab [Ω]': Zab, 'Io [A]': Io, 'io(t) [A]': senoide(Io, omega)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
