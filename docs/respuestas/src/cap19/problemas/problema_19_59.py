"""Problema 19.59 (Alexander y Sadiku, 3.ª ed., sección 19.6): los parámetros z, y, h y de transmisión desde los g.

[g] = [0.06 S, −0.4; 0.2, 2 Ω], con Δg = 0.12 + 0.08 = 0.2. Con la tabla 19.1: z = [1, −g12; g21, Δg]/g11, y = [Δg,
g12; −g21, 1]/g22, h = g⁻¹ y T = [1, g22; g11, Δg]/g21.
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
    g = np.array([[0.06, -0.4], [0.2, 2.0]])
    dg = np.linalg.det(g)
    z = np.array([[1, -g[0, 1]], [g[1, 0], dg]]) / g[0, 0]
    y = np.array([[dg, g[0, 1]], [-g[1, 0], 1]]) / g[1, 1]
    h = np.linalg.inv(g)
    T = np.array([[1, g[1, 1]], [g[0, 0], dg]]) / g[1, 0]
    return {
        **entradas(z, 'a) z11 [Ω]', 'a) z12 [Ω]', 'a) z21 [Ω]', 'a) z22 [Ω]'),
        **entradas(y, 'b) y11 [S]', 'b) y12 [S]', 'b) y21 [S]', 'b) y22 [S]'),
        **entradas(h, 'c) h11 [Ω]', 'c) h12', 'c) h21', 'c) h22 [S]'),
        **entradas(T, 'd) A', 'd) B [Ω]', 'd) C [S]', 'd) D'),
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
