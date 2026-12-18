"""Problema 19.70 (Alexander y Sadiku, 3.ª ed., sección 19.7): conexión paralelo-serie de dos redes z.

Figura 19.117: entradas en paralelo y salidas en serie de dos redes z: [25, 20; 5, 10] Ω y [50, 25; 25, 30] Ω. En la
conexión paralelo-serie se suman los g, y g = [1, −z12; z21, Δz]/z11 de cada una (tabla 19.1). Se supone que las dos
redes cumplen la condición de puerto en la conexión.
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


def g_de_z(z):
    """Parámetros g desde los z (tabla 19.1)."""
    return np.array([[1, -z[0, 1]], [z[1, 0], np.linalg.det(z)]]) / z[0, 0]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    g = g_de_z(np.array([[25.0, 20.0], [5.0, 10.0]])) + g_de_z(np.array([[50.0, 25.0], [25.0, 30.0]]))
    return {
        **entradas(g, 'g11 [S]', 'g12', 'g21', 'g22 [Ω]'),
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
