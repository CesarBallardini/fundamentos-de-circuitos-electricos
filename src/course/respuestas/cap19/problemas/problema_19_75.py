"""Problema 19.75 (Alexander y Sadiku, 3.ª ed., sección 19.7): una red z y una red y en cascada.

Figura 19.121: na con [z] = [8, 6; 4, 5] Ω y Nb con [y] = [8, −4; 2, 10] S en cascada; fuente ideal Vi y carga de 2 Ω.
Con la tabla 19.1, Ta = [z11, Δz; 1, z22]/z21 y Tb = −[y22, 1; Δy, y11]/y21; T = Ta·Tb, e y = [D, −ΔT; −1, A]/B. b) Con
la carga, Vo/Vi = ZL/(A·ZL + B).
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
    za = np.array([[8.0, 6.0], [4.0, 5.0]])
    yb = np.array([[8.0, -4.0], [2.0, 10.0]])
    Ta = np.array([[za[0, 0], np.linalg.det(za)], [1, za[1, 1]]]) / za[1, 0]
    Tb = -np.array([[yb[1, 1], 1], [np.linalg.det(yb), yb[0, 0]]]) / yb[1, 0]
    T = Ta @ Tb

    A, B, C, D = T[0, 0], T[0, 1], T[1, 0], T[1, 1]
    dT = A * D - B * C
    y = np.array([[D, -dT], [-1, A]]) / B
    return {
        **entradas(y, 'a) y11 [S]', 'a) y12 [S]', 'a) y21 [S]', 'a) y22 [S]'),
        'b) Vo/Vi': float(2 / (A * 2 + B)),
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
