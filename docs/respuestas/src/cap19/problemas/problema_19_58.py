"""Problema 19.58 (Alexander y Sadiku, 3.ª ed., sección 19.6): parámetros y y de transmisión desde dos ecuaciones.

V1 = I1 + 2·V2 e I2 = −2·I1 + 0.4·V2 son las ecuaciones h: [h] = [1 Ω, 2; −2, 0.4 S], con Δh = 0.4 + 4 = 4.4. Con la
tabla 19.1, y = [1, −h12; h21, Δh]/h11 y T = [−Δh, −h11; −h22, −1]/h21.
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
    h = np.array([[1.0, 2.0], [-2.0, 0.4]])
    dh = np.linalg.det(h)
    y = np.array([[1, -h[0, 1]], [h[1, 0], dh]]) / h[0, 0]
    T = np.array([[-dh, -h[0, 0]], [-h[1, 1], -1]]) / h[1, 0]
    return {
        **entradas(y, 'a) y11 [S]', 'a) y12 [S]', 'a) y21 [S]', 'a) y22 [S]'),
        **entradas(T, 'b) A', 'b) B [Ω]', 'b) C [S]', 'b) D'),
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
