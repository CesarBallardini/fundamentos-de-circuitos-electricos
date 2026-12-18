"""Ejemplo 16.10 (Alexander y Sadiku, 3.ª ed., sección 16.5, p. 733): modelo de estado de un circuito de segundo orden.

La fuente vs alimenta por un inductor L (corriente i) un resistor R (corriente ix, la salida) y un capacitor C
(tensión v) en paralelo; R = 1 Ω, C = 0.25 F, L = 0.5 H. Con el estado x = [v, i]:

    dv/dt = −v/(RC) + i/C,   di/dt = −v/L + vs/L,   ix = v/R

y H(s) = C(sI − A)⁻¹B, con (sI − A)⁻¹ = adj(sI − A)/det(sI − A).

Respuesta del libro: A = [−4 4; −2 0], B = [0; 2], C = [1 0] y H(s) = 8/(s² + 4s + 8).
"""

import sys

import numpy as np


def matriz_texto(m):
    """Texto de una matriz, fila por fila: [[−4, 4], [−2, 0]] da «[-4 4; -2 0]»."""
    filas = np.atleast_2d(np.asarray(m, dtype=float))
    return '[' + '; '.join(' '.join(f'{round(x, 9) + 0.0:g}' for x in fila) for fila in filas) + ']'


def poli_texto(c):
    """Texto de un polinomio (coeficientes en potencias decrecientes de s): [2, 12, 1] da «2s^2 + 12s + 1»."""
    grado = len(c) - 1
    texto = ''
    for k, x in enumerate(c):
        x = round(float(x), 9) + 0.0
        if x == 0:
            continue
        p = grado - k
        modulo = f'{abs(x):g}'
        cuerpo = modulo if p == 0 else ('' if modulo == '1' else modulo) + ('s' if p == 1 else f's^{p}')
        if not texto:
            texto = '-' + cuerpo if x < 0 else cuerpo
        else:
            texto += (' - ' if x < 0 else ' + ') + cuerpo
    return texto or '0'


def cociente_texto(num, den):
    """«N/D», con paréntesis en los polinomios de más de un término."""
    partes = [poli_texto(c) for c in (num, den)]
    return '/'.join(f'({t})' if ' ' in t else t for t in partes)


def transferencia(a, b, c, d):
    """N(s) y D(s) de c(sI − A)⁻¹b + d, con A de 2×2: adj(sI − A) = sI + A − tr(A)·I y det = s² − tr(A)s + det A."""
    a, b, c = (np.asarray(x, dtype=float) for x in (a, b, c))
    traza = np.trace(a)
    den = np.array([1.0, -traza, np.linalg.det(a)])
    m = a - traza * np.eye(2)
    num = np.array([c @ b, c @ m @ b])
    return np.polyadd(num, d * den), den


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, Cap, L = 1.0, 0.25, 0.5
    A = [[-1.0 / (R * Cap), 1.0 / Cap], [-1.0 / L, 0.0]]
    B = [[0.0], [1.0 / L]]
    C = [[1.0 / R, 0.0]]
    num, den = transferencia(A, np.ravel(B), np.ravel(C), 0.0)
    return {
        'A': matriz_texto(A),
        'B': matriz_texto(B),
        'C': matriz_texto(C),
        'H(s)': cociente_texto(num, den),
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
