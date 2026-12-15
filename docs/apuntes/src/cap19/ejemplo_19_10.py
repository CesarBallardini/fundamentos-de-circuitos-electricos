"""Ejemplo 19.10 (Alexander y Sadiku, 3.ª ed., sección 19.6, p. 870): parámetros z y g desde los de transmisión.

[T] = [10, 1.5 Ω; 2 S, 4], con ΔT = 40 − 3 = 37. Con la tabla 19.1, z = [A, ΔT; 1, D]/C y g = [C, −ΔT; 1, B]/A. Como ΔT
≠ 1, la red no es recíproca (z12 ≠ z21).

 Respuesta del libro: [z] = [5, 18.5; 0.5, 2] Ω, [g] = [0.2 S, −3.7; 0.1, 0.15 Ω].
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
    A, B, C, D = 10.0, 1.5, 2.0, 4.0
    dT = A * D - B * C
    z = np.array([[A, dT], [1, D]]) / C
    g = np.array([[C, -dT], [1, B]]) / A
    return {
        **entradas(z, 'z11 [Ω]', 'z12 [Ω]', 'z21 [Ω]', 'z22 [Ω]'),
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
