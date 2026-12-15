"""Ejemplo 6.9 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 229): corriente y energía de un inductor.

Un inductor de 5 H, sin corriente en t = 0, tiene la tensión v = 30t² V. Por (6.10), i = (1/L)∫₀ᵗ v dτ = 2t³ A; a
los 5 s, w = Li²/2. Se comprueba integrando la potencia p = v·i = 60t⁵ W entre 0 y 5 s.

Respuesta del libro: i = 2t³ A y w = 156.25 kJ en t = 5 s.
"""

import sys

from scipy import integrate


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 5.0  # H

    def v(t):
        return 30 * t**2  # V

    def i(t):
        return integrate.quad(v, 0.0, t)[0] / L  # A, con i(0) = 0

    i5 = i(5.0)
    w_potencia = integrate.quad(lambda t: v(t) * 2 * t**3, 0.0, 5.0)[0]  # ∫ v·i dt, con i = 2t³
    return {
        'i(t) [A]': '$2t^3$',
        'i(5 s) [A]': i5,
        'w(5 s) [kJ]': 0.5 * L * i5**2 / 1e3,
        'w por la potencia [kJ]': w_potencia / 1e3,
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
