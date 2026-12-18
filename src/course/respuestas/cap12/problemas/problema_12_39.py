"""Problema 12.39 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia de una delta desbalanceada con líneas de 5 Ω.

Fuente en delta de 100 V (abc, Vab a 0°), líneas de 5 Ω y delta desbalanceada: AB 8 − j6 Ω, BC 10 Ω,
CA 4 + j3 Ω. La fuente pasa a su estrella equivalente (Van = (Vab − Vca)/3, etc.); con las tensiones de nodo
de la carga (nodos 1, 2, 3 = a, b, c; 4, 5, 6 = A, B, C) se calculan las corrientes de fase y P = Σ|I|²R.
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
    vab, vbc, vca = terna(fasor(100, 0))
    estrella = ((vab - vca) / 3, (vbc - vab) / 3, (vca - vbc) / 3)
    zab, zbc, zca = 8 - 6j, 10, 4 + 3j
    impedancias = [(1, 4, 5), (2, 5, 5), (3, 6, 5), (4, 5, zab), (5, 6, zbc), (6, 4, zca)]
    v, _ = mna(impedancias, [(1, 0, estrella[0]), (2, 0, estrella[1]), (3, 0, estrella[2])], 6)
    fases = ((v[3] - v[4]) / zab, (v[4] - v[5]) / zbc, (v[5] - v[3]) / zca)
    return {'P carga [W]': sum(abs(i) ** 2 * complex(zf).real for i, zf in zip(fases, (zab, zbc, zca), strict=True))}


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
