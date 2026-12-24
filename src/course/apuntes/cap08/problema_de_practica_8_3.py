"""Problema de práctica 8.3 (Alexander y Sadiku, 3.ª ed., sección 8.3, p. 324): raíces de un RLC en serie.

Figura 8.8 con R = 10 Ω, L = 5 H y C = 2 mF: α = R/(2L), ω0 = 1/√(LC) y s1,2 = −α ± √(α² − ω0²); con α < ω0
las raíces son −α ± jωd, con ωd = √(ω0² − α²).

Respuesta del libro: 1, 10, −1 ± j9.95, subamortiguada.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C = 10.0, 5.0, 2e-3  # Ω, H, F
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    if alfa > omega0:
        caso = 'sobreamortiguado'
    elif math.isclose(alfa, omega0):
        caso = 'críticamente amortiguado'
    else:
        caso = 'subamortiguado'
    omega_d = math.sqrt(max(omega0**2 - alfa**2, 0.0))
    return {
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'Re s1,2 [Np/s]': -alfa,
        'ωd [rad/s]': omega_d,
        'caso': caso,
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
