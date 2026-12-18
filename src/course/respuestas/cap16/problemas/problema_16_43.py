"""Problema 16.43 (Alexander y Sadiku, 3.ª ed., sección 16.5): ecuaciones de estado del RLC serie de 16.1.

El lazo serie de 16.1 (1 Ω, 1 F, 1 H, entrada vs). Con x1 = vC y x2 = i:

    dvC/dt = i/C,   di/dt = (vs − R·i − vC)/L,   y = i

La salida ante un escalón unitario es Y = H(s)/s, con H = C(sI − A)⁻¹B.
"""

import cmath
import math
import sys

import numpy as np
from scipy.signal import residue


def inversa(num, den, t):
    """Valor en t > 0 de la inversa de N(s)/D(s), por fracciones parciales (sin los impulsos de la parte entera).

    residue da los residuos r y los polos p; un polo repetido aparece seguido, con r/(s − p)^m para m = 1, 2, …,
    que en el tiempo es r·t^(m − 1)/(m − 1)!·e^(pt). Los pares complejos dan dos términos conjugados.
    """
    r, p, _ = residue(num, den)
    total = 0j
    m = 1
    for k in range(len(p)):
        m = m + 1 if k > 0 and abs(p[k] - p[k - 1]) < 1e-6 * max(1.0, abs(p[k])) else 1
        total += r[k] * t ** (m - 1) / math.factorial(m - 1) * cmath.exp(p[k] * t)
    return float(total.real)


def numero(x):
    """Un número con 4 cifras significativas, como en la página de respuestas (0 si es un residuo de redondeo)."""
    return '0' if abs(x) < 1e-12 else f'{x:.4g}'


def matriz_tex(m):
    """La matriz en KaTeX, fila por fila."""
    filas = [' & '.join(numero(x) for x in fila) for fila in np.atleast_2d(np.asarray(m, dtype=float))]
    return r'$\begin{bmatrix}' + r' \\ '.join(filas) + r'\end{bmatrix}$'


def autovalores_texto(a):
    """Los autovalores de A, ordenados por parte real y luego imaginaria; un par complejo como «−1 ± j2»."""
    valores = sorted(
        np.linalg.eigvals(np.asarray(a, dtype=float)), key=lambda z: (round(z.real, 12), round(z.imag, 12))
    )
    textos = []
    for z in valores:
        if abs(z.imag) < 1e-12:
            textos.append(numero(z.real))
        elif z.imag > 0:
            textos.append(f'{numero(z.real)} ± j{numero(z.imag)}')
    return ', '.join(textos).replace('-', '−')


def transferencia(a, b, c, d):
    """N(s) y D(s) de c(sI − A)⁻¹b + d, con A de 2×2: adj(sI − A) = sI + A − tr(A)·I y det = s² − tr(A)s + det A."""
    a, b, c = (np.asarray(x, dtype=float) for x in (a, b, c))
    traza = np.trace(a)
    den = np.array([1.0, -traza, np.linalg.det(a)])
    m = a - traza * np.eye(2)
    num = np.array([c @ b, c @ m @ b])
    return np.polyadd(num, d * den), den


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, Cap = 1.0, 1.0, 1.0
    A = [[0.0, 1.0 / Cap], [-1.0 / L, -R / L]]
    B = [[0.0], [1.0 / L]]
    C = [[0.0, 1.0]]
    D = [[0.0]]
    num, den = transferencia(A, np.ravel(B), np.ravel(C), 0.0)
    den = np.polymul(den, [1.0, 0.0])  # Y = H/s
    return {
        'A': matriz_tex(A),
        'B': matriz_tex(B),
        'C': matriz_tex(C),
        'D': matriz_tex(D),
        'autovalores': autovalores_texto(A),
        'i(t) [A]': r'$1.155e^{-0.5t}\sin(0.866t)$',
        'i(1 s) [A]': inversa(num, den, 1.0),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
