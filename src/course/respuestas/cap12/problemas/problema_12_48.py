"""Problema 12.48 (Alexander y Sadiku, 3.ª ed., sección 12.7): estrella de 240 V con una delta desbalanceada.

Estrella de 240 V rms (abc) que alimenta, por líneas de 2 + j3 Ω, una delta de 40 + j15 Ω (AB), 60 Ω (BC)
y 18 − j12 Ω (CA). Análisis nodal (nodos 1, 2, 3 = a, b, c; 4, 5, 6 = A, B, C); la fuente entrega Σ Vfase·I*.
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
    va, vb, vc = terna(fasor(240, 0))
    zl = 2 + 3j
    impedancias = [(1, 4, zl), (2, 5, zl), (3, 6, zl), (4, 5, 40 + 15j), (5, 6, 60), (6, 4, 18 - 12j)]
    _, i = mna(impedancias, [(1, 0, va), (2, 0, vb), (3, 0, vc)], 6)
    return {
        'a) IaA [A]': i[0],
        'a) IbB [A]': i[1],
        'a) IcC [A]': i[2],
        'b) S fuente [VA]': sum(v * x.conjugate() for v, x in zip((va, vb, vc), i, strict=True)),
    }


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
