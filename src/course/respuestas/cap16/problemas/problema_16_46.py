"""Problema 16.46 (Alexander y Sadiku, 3.ª ed., sección 16.5): estado de una red con fuente de tensión y de corriente.

Estado x1 = iL y x2 = vo; entradas z = [vs, is]. Con L = 1 H, C = 2 F y R = 4 Ω:

    L·diL/dt = vs − vo,   C·dvo/dt = iL − vo/R + is,   y = vo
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
    L, Cap, R = 1.0, 2.0, 4.0
    A = [[0.0, -1.0 / L], [1.0 / Cap, -1.0 / (R * Cap)]]
    B = [[1.0 / L, 0.0], [0.0, 1.0 / Cap]]
    C = [[0.0, 1.0]]
    D = [[0.0, 0.0]]
    return {
        'A': matriz_tex(A),
        'B': matriz_tex(B),
        'C': matriz_tex(C),
        'D': matriz_tex(D),
        'autovalores': autovalores_texto(A),
        'Vo/Vs': r'$\frac{0.5}{s^{2} + 0.125s + 0.5}$',
        'Vo/Is [Ω]': r'$\frac{0.5s}{s^{2} + 0.125s + 0.5}$',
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
