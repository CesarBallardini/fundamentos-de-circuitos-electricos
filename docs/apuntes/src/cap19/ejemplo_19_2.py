"""Ejemplo 19.2 (Alexander y Sadiku, 3.ª ed., sección 19.2, p. 854): corrientes de una red z con fuente y carga.

Figura 19.10: [z] = [40, j20; j30, 50] Ω, 100∠0° V en el puerto 1 y 10 Ω en el puerto 2. Con V2 = −10·I2, las dos
ecuaciones (19.1) quedan [40, j20; j30, 50 + 10]·[I1, I2] = [100, 0].

 Respuesta del libro: I1 = 2∠0° A, I2 = 1∠−90° A.
"""

import sys

import numpy as np


def limpio(x, mayor=0.0):
    """X sin el redondeo: 0 si |x| ≤ 1e-10·mayor, y sin la parte real o imaginaria menor que 1e-11·|x|."""
    x = 0j if abs(x) <= 1e-10 * mayor else complex(x)
    re = 0.0 if abs(x.real) <= 1e-11 * abs(x) else x.real
    im = 0.0 if abs(x.imag) <= 1e-11 * abs(x) else x.imag
    return complex(re + 0.0, im + 0.0) if im else re + 0.0  # float si es real; + 0.0 quita el signo de −0


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z = np.array([[40, 20j], [30j, 50]])
    I1, I2 = np.linalg.solve(z + np.diag([0, 10]), [100, 0])  # V2 = −10·I2
    return {
        'I1 [A]': limpio(I1),
        'I2 [A]': limpio(I2),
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
