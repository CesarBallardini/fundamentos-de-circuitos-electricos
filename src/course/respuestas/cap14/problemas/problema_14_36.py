"""Problema 14.36 (Alexander y Sadiku, 3.ª ed., sección 14.6): RLC en paralelo desde su admitancia en resonancia.

Un RLC en paralelo tiene una admitancia de 25 mS en la resonancia, Q = 80 y ω0 = 200 krad/s. En la resonancia
Y = 1/R, así que R = 1/Y; Q = ω0RC da C = Q/(ω0R), L = 1/(ω0²C), B = ω0/Q y
ω1,2 = ∓B/2 + √(ω0² + (B/2)²). «La mitad de la banda» se entiende como la frecuencia de resonancia.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Y, Q, omega0 = 25e-3, 80.0, 2e5
    R = 1 / Y
    C = Q / (omega0 * R)
    B = omega0 / Q
    raiz = math.sqrt(omega0**2 + (B / 2) ** 2)
    return {
        'R [Ω]': R,
        'L [H]': 1 / (omega0**2 * C),
        'C [F]': C,
        'B [rad/s]': B,
        'ω1 [rad/s]': raiz - B / 2,
        'ω2 [rad/s]': raiz + B / 2,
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
