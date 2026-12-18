"""Problema 19.57 (Alexander y Sadiku, 3.ª ed., sección 19.6): los otros cinco conjuntos desde los de transmisión.

[T] = [3, 20 Ω; 1 S, 7], con ΔT = 21 − 20 = 1 (recíproca). Con la tabla 19.1: z = [A, ΔT; 1, D]/C, y = [D, −ΔT; −1,
A]/B, h = [B, ΔT; −1, C]/D, g = [C, −ΔT; 1, B]/A y t = [D, B; C, A]/ΔT.
"""

import sys

import numpy as np


def limpio(x, mayor=0.0):
    """X sin el redondeo: 0 si |x| ≤ 1e-10·mayor, y sin la parte real o imaginaria menor que 1e-11·|x|."""
    x = 0j if abs(x) <= 1e-10 * mayor else complex(x)
    re = 0.0 if abs(x.real) <= 1e-11 * abs(x) else x.real
    im = 0.0 if abs(x.imag) <= 1e-11 * abs(x) else x.imag
    return complex(re + 0.0, im + 0.0) if im else re + 0.0  # float si es real; + 0.0 quita el signo de −0


def entradas(m, *claves):
    """Las cuatro entradas de la matriz m, por filas, con sus claves y sin el redondeo (relativo a la mayor)."""
    mayor = float(np.max(np.abs(m)))
    return {clave: limpio(x, mayor) for clave, x in zip(claves, np.ravel(m), strict=True)}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    T = np.array([[3.0, 20.0], [1.0, 7.0]])

    A, B, C, D = T[0, 0], T[0, 1], T[1, 0], T[1, 1]
    dT = A * D - B * C
    z = np.array([[A, dT], [1, D]]) / C
    y = np.array([[D, -dT], [-1, A]]) / B
    h = np.array([[B, dT], [-1, C]]) / D
    g = np.array([[C, -dT], [1, B]]) / A
    t = np.array([[D, B], [C, A]]) / dT
    return {
        **entradas(z, 'z11 [Ω]', 'z12 [Ω]', 'z21 [Ω]', 'z22 [Ω]'),
        **entradas(y, 'y11 [S]', 'y12 [S]', 'y21 [S]', 'y22 [S]'),
        **entradas(h, 'h11 [Ω]', 'h12', 'h21', 'h22 [S]'),
        **entradas(g, 'g11 [S]', 'g12', 'g21', 'g22 [Ω]'),
        **entradas(t, 'a', 'b [Ω]', 'c [S]', 'd'),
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
