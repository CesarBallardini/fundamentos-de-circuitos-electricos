"""Problema 19.68 (Alexander y Sadiku, 3.ª ed., sección 19.7): parámetros h de dos π en paralelo.

Figura 19.115: dos π en paralelo: una de 2 Ω en sus tres ramas y otra de 1 Ω. Una π de admitancias Ya, Yb (serie) e Yc
tiene y = [Ya + Yb, −Yb; −Yb, Yb + Yc]; en paralelo se suman, y con la tabla 19.1, h11 = 1/y11, h12 = −y12/y11, h21 =
y21/y11 y h22 = Δy/y11.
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


def y_pi(ya, yb, yc):
    """Parámetros y de una π: ya en el puerto 1, yb en serie, yc en el puerto 2."""
    return np.array([[ya + yb, -yb], [-yb, yb + yc]])


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    y = y_pi(0.5, 0.5, 0.5) + y_pi(1.0, 1.0, 1.0)  # en paralelo se suman los y
    dy = np.linalg.det(y)
    h = np.array([[1, -y[0, 1]], [y[1, 0], dy]]) / y[0, 0]
    return {
        **entradas(h, 'h11 [Ω]', 'h12', 'h21', 'h22 [S]'),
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
