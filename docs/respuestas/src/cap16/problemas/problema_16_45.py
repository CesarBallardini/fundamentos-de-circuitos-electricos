"""Problema 16.45 (Alexander y Sadiku, 3.ª ed., sección 16.5): estado de una red RLC con dos fuentes de tensión.

Estado x1 = vC (+ del lado de v1) y x2 = iL (del nodo o hacia v2); entradas z = [v1, v2]; salida vo = v1 − vC.
Con R = 2 Ω, C = 1/4 F y L = 1 H, la LCK en o y la tensión del inductor dan

    C·dvC/dt = vo/2 + iL,   L·diL/dt = vo − v2

Las funciones de transferencia, C(sI − A)⁻¹B + D, tienen el denominador s² + 2s + 4.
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
    R, Cap, L = 2.0, 0.25, 1.0
    A = [[-1.0 / (R * Cap), 1.0 / Cap], [-1.0 / L, 0.0]]
    B = [[1.0 / (R * Cap), 0.0], [1.0 / L, -1.0 / L]]
    C = [[-1.0, 0.0]]
    D = [[1.0, 0.0]]
    return {
        'A': matriz_tex(A),
        'B': matriz_tex(B),
        'C': matriz_tex(C),
        'D': matriz_tex(D),
        'autovalores': autovalores_texto(A),
        'Vo/V1': r'$\frac{s^{2}}{s^{2} + 2s + 4}$',
        'Vo/V2': r'$\frac{4}{s^{2} + 2s + 4}$',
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
