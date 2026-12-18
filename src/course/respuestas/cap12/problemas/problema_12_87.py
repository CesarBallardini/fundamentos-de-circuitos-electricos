"""Problema 12.87 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): monofásico de tres hilos a 60 Hz.

Dos fuentes de 115∠0° V a 60 Hz; hilos de 1 Ω y neutro de 2 Ω; cargas de 20 Ω entre el hilo superior y el
neutro, 30 Ω entre el neutro y el inferior, y 15 Ω con 50 mH entre los extremos. Análisis nodal (nodos 1, 2 =
bornes de las fuentes; 3, 4, 5 = cargas arriba, al medio y abajo); S = V·I* de cada fuente, con la corriente que
sale de su borne +; In va del punto medio de las fuentes hacia las cargas por el neutro.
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
    zx = 15 + 1j * 2 * math.pi * 60 * 50e-3
    impedancias = [(1, 3, 1), (0, 4, 2), (2, 5, 1), (3, 4, 20), (4, 5, 30), (3, 5, zx)]
    v, i = mna(impedancias, [(1, 0, 115), (0, 2, 115)], 5)
    return {'In [A]': -v[3] / 2, 'S1 [VA]': 115 * i[0].conjugate(), 'S2 [VA]': 115 * i[1].conjugate()}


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
