"""Problema 8.52 (Alexander y Sadiku, 3.ª ed., sección 8.6): R y C a partir de la respuesta escalón.

Un RLC paralelo con L = 50 mH tiene la respuesta escalón 10 + 20e^(−300t)(cos 400t − 2 sen 400t) V. Su envolvente
da α = 300 = 1/(2RC) y su oscilación ωd = 400; ω0² = α² + ωd² = 1/(LC) da C, y después α da R.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    alfa, omega_d, L = 300.0, 400.0, 50e-3  # Np/s, rad/s, H
    omega0 = math.hypot(alfa, omega_d)
    C = 1 / (omega0**2 * L)  # F
    R = 1 / (2 * alfa * C)  # Ω
    return {'ω0 [rad/s]': omega0, 'R [Ω]': R, 'C [µF]': C * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
