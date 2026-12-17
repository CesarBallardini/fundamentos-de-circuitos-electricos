"""Ejemplo 12.12 (Alexander y Sadiku, 3.ª ed., sección 12.9, pp. 530–534): Δ-Δ desbalanceado y corriente de la fuente.

Figura 12.30: fuente en delta con Vab = 208∠10°, Vbc = 208∠−110°, Vca = 208∠130° V, líneas de 2 + j5 Ω y
delta desbalanceada de 50 Ω (AB), j30 Ω (BC) y −j40 Ω (CA). Las corrientes de línea y de la carga se obtienen del
análisis nodal con la estrella equivalente de la fuente (Van = (Vab − Vca)/3, etc.). La corriente Iab dentro de la
fuente queda fijada si las tres fuentes tienen la misma impedancia interna: entonces Iab + Ibc + Ica = 0 y, con la
LCK en a y en b, Iab = (IbB − IaA)/3.

Respuesta del libro: Iab = 5.959∠−177.2° A (el libro imprime 5.595, una errata; su salida de PSpice dice 5.959), IbB =
9.106∠168.5° A, IBC = 5.5∠172.5° A.
"""

import cmath
import math
import sys

import numpy as np


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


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
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    vab, vbc, vca = fasor(208, 10), fasor(208, -110), fasor(208, 130)
    estrella = ((vab - vca) / 3, (vbc - vab) / 3, (vca - vbc) / 3)  # Van, Vbn, Vcn equivalentes
    zl = 2 + 5j
    # Nodos: 1, 2, 3 = bornes a, b, c de la estrella equivalente; 4, 5, 6 = vértices A, B, C de la carga.
    impedancias = [(1, 4, zl), (2, 5, zl), (3, 6, zl), (4, 5, 50), (5, 6, 30j), (6, 4, -40j)]
    v, i = mna(impedancias, [(1, 0, estrella[0]), (2, 0, estrella[1]), (3, 0, estrella[2])], 6)
    ia, ib = i[0], i[1]  # IaA, IbB
    return {'Iab [A]': (ib - ia) / 3, 'IbB [A]': ib, 'IBC [A]': (v[4] - v[5]) / 30j}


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
