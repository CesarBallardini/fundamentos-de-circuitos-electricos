"""Problema 19.12 (Alexander y Sadiku, 3.ª ed., sección 19.2): corrientes y tensiones de una red z con fuente y carga.

Figura 19.73: una fuente de 3 A con 4 Ω en paralelo y 2 Ω en serie hacia el puerto 1; [z] = [10, −6; −4, 12] Ω; 10 Ω en
el puerto 2. El Norton (3 A, 4 Ω) más los 2 Ω es un Thevenin de 12 V con 6 Ω: V1 = 12 − 6·I1 y V2 = −10·I2. En las
ecuaciones z queda (z + diag(6, 10))·[I1, I2] = [12, 0].
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z = np.array([[10.0, -6.0], [-4.0, 12.0]])
    I1, I2 = np.linalg.solve(z + np.diag([6.0, 10.0]), [12.0, 0.0])
    return {
        'I1 [A]': float(I1),
        'I2 [A]': float(I2),
        'V1 [V]': float(12 - 6 * I1),
        'V2 [V]': float(-10 * I2),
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
