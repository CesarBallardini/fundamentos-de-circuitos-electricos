"""Ejemplo 19.12 (Alexander y Sadiku, 3.ª ed., sección 19.7, p. 874): una red z en serie con un resistor común.

Figura 19.42: el bloque [za] = [12, 8; 8, 20] Ω tiene sus bornes inferiores unidos y a tierra por 10 Ω, que es una red
con los cuatro z iguales a 10 Ω; en serie se suman los z. Con 5 Ω en la fuente y 20 Ω de carga, (z + diag(5, 20))·[I1,
I2] = [Vs, 0] y V2 = −20·I2, con Vs = 1 V.

 Respuesta del libro: V2/Vs = 0.3509.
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
    z = np.array([[12.0, 8.0], [8.0, 20.0]]) + np.full((2, 2), 10.0)  # en serie se suman los z
    I1, I2 = np.linalg.solve(z + np.diag([5.0, 20.0]), [1.0, 0.0])  # Vs = 1 V
    return {
        **entradas(z, 'z11 [Ω]', 'z12 [Ω]', 'z21 [Ω]', 'z22 [Ω]'),
        'V2/Vs': float(-20 * I2),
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
