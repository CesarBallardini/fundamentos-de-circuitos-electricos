"""Problema 8.7 (Alexander y Sadiku, 3.ª ed., sección 8.3): tipo de respuesta de un RLC serie.

RLC serie con R = 10 kΩ, L = 0.1 mH y C = 10 µF. Se comparan α = R/2L y ω0 = 1/√(LC): α > ω0 es sobreamortiguado,
α = ω0 críticamente amortiguado y α < ω0 subamortiguado.
"""

import math
import sys


def tipo(alfa, omega0):
    """Tipo de amortiguamiento a partir de α y ω0."""
    if math.isclose(alfa, omega0, rel_tol=1e-9):
        return 'críticamente amortiguado'
    return 'sobreamortiguado' if alfa > omega0 else 'subamortiguado'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 10e3, 0.1e-3, 10e-6  # Ω, H, F
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    return {'α [Np/s]': alfa, 'ω0 [rad/s]': omega0, 'caso': tipo(alfa, omega0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
