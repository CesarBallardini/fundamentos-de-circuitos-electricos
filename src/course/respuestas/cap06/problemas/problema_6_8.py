"""Problema 6.8 (Alexander y Sadiku, 3.ª ed., sección 6.2): constantes de la tensión de un capacitor.

Capacitor de 4 mF a 50 V hasta t = 0; después v = A·e^(−100t) + B·e^(−600t) V, con i(0⁺) = 2 A. La tensión no
salta: A + B = 50; y la corriente inicial es C dv/dt en 0: C(−100A − 600B) = 2. Luego w(0) = Cv²/2 e
i(t) = C dv/dt = C(−100A e^(−100t) − 600B e^(−600t)).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 4e-3  # F
    A, B = np.linalg.solve([[1.0, 1.0], [-100 * C, -600 * C]], [50.0, 2.0])
    ia, ib = C * -100 * A, C * -600 * B  # A, coeficientes de i(t)
    return {
        'a) A [V]': float(A),
        'a) B [V]': float(B),
        'b) w(0) [J]': 0.5 * C * 50.0**2,
        'c) i(t) [A]': f'${ia:g}e^{{-100t}}+{ib:g}e^{{-600t}}$',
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
