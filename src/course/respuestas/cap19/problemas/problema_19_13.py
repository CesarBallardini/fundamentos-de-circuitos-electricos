"""Problema 19.13 (Alexander y Sadiku, 3.ª ed., sección 19.2): potencia en la carga de una red z.

Figura 19.74: 50∠0° V eficaces con 10 Ω; [z] = [40, 60; 80, 100] Ω; carga ZL = 5 + j4 Ω. Con V1 = 50 − 10·I1 y V2 =
−ZL·I2, las ecuaciones z dan (z + diag(10, ZL))·[I1, I2] = [50, 0], y P = |I2|²·Re(ZL), sin el factor ½ porque la
tensión es eficaz.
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
    z = np.array([[40, 60], [80, 100]], dtype=complex)
    ZL = 5 + 4j
    I1, I2 = np.linalg.solve(z + np.diag([10, ZL]), [50, 0])
    return {
        'I2 [A]': limpio(I2),
        'P [W]': abs(I2) ** 2 * ZL.real,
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
