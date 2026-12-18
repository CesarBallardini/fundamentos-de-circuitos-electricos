"""Problema 16.49 (Alexander y Sadiku, 3.ª ed., sección 16.5): estado con la derivada de la entrada.

La ecuación y″ + 5y′ + 6y = z′ + z tiene H(s) = (s + 1)/(s² + 5s + 6). En la forma canónica controlable se toma
x1 con x1″ + 5x1′ + 6x1 = z y x2 = x1′; entonces y = x1′ + x1 = x1 + x2. Hay otras elecciones de estado válidas,
con la misma H(s).
"""

import sys

import numpy as np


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


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    A = [[0.0, 1.0], [-6.0, -5.0]]  # x1″ + 5x1′ + 6x1 = z
    B = [[0.0], [1.0]]
    C = [[1.0, 1.0]]  # y = x1 + x1′
    D = [[0.0]]
    return {
        'A': matriz_tex(A),
        'B': matriz_tex(B),
        'C': matriz_tex(C),
        'D': matriz_tex(D),
        'autovalores': autovalores_texto(A),
        'H(s)': r'$\frac{s + 1}{(s + 2)(s + 3)}$',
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
