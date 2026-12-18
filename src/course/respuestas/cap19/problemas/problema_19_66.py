"""Problema 19.66 (Alexander y Sadiku, 3.ª ed., sección 19.7): conexión en serie de una red y y un resistor común.

Figura 19.113: red y con y12 = y21 = 0, y11 = 2 mS e y22 = 10 mS, cuyos dos bornes inferiores van a un nodo común y de
ahí a tierra por 100 Ω; fuente con 60 Ω y carga de 300 Ω. Es la conexión en serie de la red y (z = [1/y11, 0; 0,
1/y22]) con la red de un resistor común de 100 Ω (z = [100, 100; 100, 100]): se suman los z. Con V1 = Vs − 60·I1 y V2 =
−300·I2, (z + diag(60, 300))·[I1, I2] = [Vs, 0], y Vo/Vs = −300·I2 con Vs = 1 V.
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
    za = np.diag([1 / 2e-3, 1 / 10e-3])  # la red y, con y12 = y21 = 0
    zb = np.full((2, 2), 100.0)  # el resistor común
    z = za + zb
    I1, I2 = np.linalg.solve(z + np.diag([60.0, 300.0]), [1.0, 0.0])
    return {
        **entradas(z, 'z11 [Ω]', 'z12 [Ω]', 'z21 [Ω]', 'z22 [Ω]'),
        'Vo/Vs': float(-300 * I2),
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
