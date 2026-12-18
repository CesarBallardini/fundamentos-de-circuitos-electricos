"""Problema 12.14 (Alexander y Sadiku, 3.ª ed., sección 12.4): líneas de 1 + j2 Ω y delta de 12 + j2 Ω.

Fuente en estrella de 100 V (abc), líneas de 1 + j2 Ω y delta de 12 + j2 Ω por fase. Previsto: balanceado,
Ia = Van/(Zl + ZΔ/3). Literal: la figura tiene la fuente b invertida (Vbn = 100∠60° V) y su línea unida al
vértice C, con su 1 + j2 Ω entre C y B; esa red se resuelve por nodos (nodos 1 = a, 2 = c, 3 = A, 4 = B, 5 = C).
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
    zl, zc = 1 + 2j, 12 + 2j
    ia, ib, ic = terna(fasor(100, 0) / (zl + zc / 3))
    impedancias = [(1, 3, zl), (2, 5, zl), (3, 4, zc), (4, 5, zc), (3, 5, zc), (5, 4, zl)]
    _, i = mna(impedancias, [(1, 0, fasor(100, 0)), (2, 0, fasor(100, 120)), (5, 0, fasor(100, 60))], 5)
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'literal: Ia [A]': i[0],
        'literal: Ib [A]': i[2],
        'literal: Ic [A]': i[1],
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
