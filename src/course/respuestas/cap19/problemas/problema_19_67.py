"""Problema 19.67 (Alexander y Sadiku, 3.ª ed., sección 19.7): tres T iguales en paralelo.

Figura 19.114: tres T iguales de 30 Ω (entrada), 10 Ω (común) y 40 Ω (salida) en paralelo. Cada una tiene z = [40, 10;
10, 50] Ω e y = z⁻¹; como comparten la línea inferior, la conexión es válida y y total = 3·y. Con la tabla 19.1, A =
−y22/y21, B = −1/y21, C = −Δy/y21 y D = −y11/y21.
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
    z = np.array([[30 + 10, 10], [10, 40 + 10]])  # una T: [Z1 + Z3, Z3; Z3, Z2 + Z3]
    y = 3 * np.linalg.inv(z)  # las tres en paralelo
    dy = np.linalg.det(y)
    T = np.array([[-y[1, 1], -1], [-dy, -y[0, 0]]]) / y[1, 0]
    return {
        **entradas(T, 'A', 'B [Ω]', 'C [S]', 'D'),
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
