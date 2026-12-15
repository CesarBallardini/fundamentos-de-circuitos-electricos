"""Problema 12.60 (Alexander y Sadiku, 3.ª ed., sección 12.9): sistema monofásico de tres hilos.

Dos fuentes de 220∠0° V en serie con el punto medio a tierra; hilos de 4 Ω; Z1 = 15 − j10 Ω entre el hilo
superior y el neutro, Z2 = 30 + j20 Ω entre el neutro y el inferior, Z3 = 12 + j5 Ω entre los hilos extremos.
Análisis nodal (nodos 1 = fuente superior, 2 = fuente inferior, 3, 4, 5 = extremos de las cargas arriba, al
medio y abajo); Io baja por Z3.
"""

import math
import sys

import numpy as np


def mna(impedancias, fuentes, n):
    """Análisis nodal modificado de una red de fasores: (tensiones de los nodos 1…n, corrientes de las fuentes).

    impedancias: (nodo, nodo, Z); fuentes: (nodo +, nodo −, V); el nodo 0 es la referencia. La corriente de cada
    fuente es la que entrega por su borne + al circuito.
    """
    m = len(fuentes)
    A = np.zeros((n + m, n + m), dtype=complex)
    b = np.zeros(n + m, dtype=complex)
    for p, q, z in impedancias:
        for x, y in ((p, q), (q, p)):
            if x:
                A[x - 1, x - 1] += 1 / z
                if y:
                    A[x - 1, y - 1] -= 1 / z
    for k, (p, q, v) in enumerate(fuentes):
        for nodo, signo in ((p, 1), (q, -1)):
            if nodo:
                A[nodo - 1, n + k] += signo
                A[n + k, nodo - 1] += signo
        b[n + k] = v
    x = np.linalg.solve(A, b)
    return x[:n], -x[n:]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z1, z2, z3 = 15 - 10j, 30 + 20j, 12 + 5j
    impedancias = [(1, 3, 4), (0, 4, 4), (2, 5, 4), (3, 4, z1), (4, 5, z2), (3, 5, z3)]
    v, _ = mna(impedancias, [(1, 0, 220), (0, 2, 220)], 5)
    return {'Io [A]': (v[2] - v[4]) / z3}


def main():
    """Imprime cada magnitud, «nombre = valor unidad»; un fasor, además, con su módulo y su ángulo."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω, ∠ y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: se imprime 0.
            real, imag = (x if abs(x) > 1e-9 * abs(valor) else 0.0 for x in (valor.real, valor.imag))
            modulo = f'{abs(valor):.6g} {unidad}'.rstrip()
            print(f'{nombre} = {real:.6g}{imag:+.6g}j {unidad}'.rstrip())
            print(f'{" " * len(nombre)} = {modulo} ∠ {math.degrees(math.atan2(imag, real)):.6g}°')
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
