"""Ejemplo 16.12 (Alexander y Sadiku, 3.ª ed., sección 16.5, p. 736): modelo de estado de una ecuación diferencial.

La ecuación y″ + 3y′ + 2y = 5z con x1 = y y x2 = y′: dx1/dt = x2 y dx2/dt = −2x1 − 3x2 + 5z, con y = x1. La
última fila de A son los coeficientes de la ecuación con el signo cambiado; H(s) = C(sI − A)⁻¹B es la misma que
se obtiene transformando la ecuación.

Respuesta del libro: A = [0 1; −2 −3], B = [0; 5], C = [1 0] y H(s) = 5/(s² + 3s + 2) = 5/[(s + 1)(s + 2)].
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
    a1, a0, b0 = 3.0, 2.0, 5.0  # y″ + a1·y′ + a0·y = b0·z
    A = [[0.0, 1.0], [-a0, -a1]]
    B = [[0.0], [b0]]
    C = [[1.0, 0.0]]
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
