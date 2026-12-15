"""Ejemplo 8.3 (Alexander y Sadiku, 3.ª ed., sección 8.3, p. 324): raíces de un RLC serie.

RLC serie sin fuente con R = 40 Ω, L = 4 H y C = 1/4 F: α = R/2L, ω0 = 1/√(LC) y las raíces
s = −α ± √(α² − ω0²).

Respuesta del libro: s1 = −0.101 y s2 = −9.899; sobreamortiguado.
"""

import math
import sys


def tipo(alfa, omega0):
    """Tipo de amortiguamiento a partir de α y ω0."""
    if math.isclose(alfa, omega0, rel_tol=1e-9):
        return 'críticamente amortiguado'
    return 'sobreamortiguado' if alfa > omega0 else 'subamortiguado'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C = 40.0, 4.0, 0.25  # Ω, H, F
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * C)
    raiz = math.sqrt(alfa**2 - omega0**2)
    return {
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        's1 [1/s]': -alfa + raiz,
        's2 [1/s]': -alfa - raiz,
        'caso': tipo(alfa, omega0),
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
