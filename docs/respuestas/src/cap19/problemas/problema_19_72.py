"""Problema 19.72 (Alexander y Sadiku, 3.ª ed., sección 19.7): conexión serie-paralelo de dos redes h.

Figura 19.119: entradas en serie y salidas en paralelo de dos redes h: [25 Ω, 4; −4, 1 S] y [16 Ω, 1; −1, 0.5 S]. En la
conexión serie-paralelo se suman los h: h = [41, 5; −5, 1.5], y z = [Δh, h12; −h21, 1]/h22 (tabla 19.1). Se supone que
las dos redes cumplen la condición de puerto en la conexión.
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
    h = np.array([[25.0, 4.0], [-4.0, 1.0]]) + np.array([[16.0, 1.0], [-1.0, 0.5]])
    z = np.array([[np.linalg.det(h), h[0, 1]], [-h[1, 0], 1]]) / h[1, 1]
    return {
        **entradas(z, 'z11 [Ω]', 'z12 [Ω]', 'z21 [Ω]', 'z22 [Ω]'),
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
