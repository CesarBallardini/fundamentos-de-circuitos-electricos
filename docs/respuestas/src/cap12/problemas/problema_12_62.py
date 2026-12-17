"""Problema 12.62 (Alexander y Sadiku, 3.ª ed., sección 12.9): fuente en delta a 60 Hz y estrella de R, C y L.

Fuente en delta de 110 V (abc) a 60 Hz, líneas de 1 Ω y 2 mH, estrella sin neutro de 16 Ω, 133 µF y 27 mH.
Las corrientes de línea se obtienen de la estrella equivalente de la fuente por análisis nodal (nodos 1, 2, 3 = a, b,
c; 4, 5, 6 = A, B, C; 7 = N). Dentro de la delta, con las tres fuentes iguales, la corriente que circula es nula
e Iab = (IbB − IaA)/3.
"""

import cmath
import math
import sys

import numpy as np


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def terna(va, secuencia='abc'):
    """Las tres tensiones (o corrientes) balanceadas que empiezan en va: (Va, Vb, Vc)."""
    giro = -120.0 if secuencia == 'abc' else 120.0
    return va, va * fasor(1, giro), va * fasor(1, -giro)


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
    w = 2 * math.pi * 60
    vab, vbc, vca = terna(fasor(110, 0))
    estrella = ((vab - vca) / 3, (vbc - vab) / 3, (vca - vbc) / 3)
    zl = 1 + 1j * w * 2e-3
    impedancias = [
        (1, 4, zl),
        (2, 5, zl),
        (3, 6, zl),
        (4, 7, 16),
        (5, 7, 1 / (1j * w * 133e-6)),
        (6, 7, 1j * w * 27e-3),
    ]
    _, i = mna(impedancias, [(1, 0, estrella[0]), (2, 0, estrella[1]), (3, 0, estrella[2])], 7)
    return {'Iab [A]': (i[1] - i[0]) / 3, 'IbB [A]': i[1]}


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
