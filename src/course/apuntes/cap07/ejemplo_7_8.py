"""Ejemplo 7.8 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 272): una señal por tramos con un escalón y una rampa.

La señal vale 3 para t < 0, −2 entre 0 y 1, y 2t − 4 para t > 1. El salto de −5 en t = 0 es −5u(t); el cambio
de pendiente de 0 a 2 en t = 1 es 2r(t − 1), y como 2t − 4 vale −2 en t = 1 no hay salto allí. Se evalúa la
expresión en un punto de cada tramo.

Respuesta del libro: g(t) = 3 − 5u(t) + 2r(t − 1).
"""

import sys

import numpy as np


def u(t):
    """Escalón unitario: 1 para t ≥ 0 y 0 antes."""
    return np.where(np.asarray(t, dtype=float) >= 0, 1.0, 0.0)


def r(t):
    """Rampa unitaria: t para t ≥ 0 y 0 antes."""
    t = np.asarray(t, dtype=float)
    return t * u(t)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""

    def g(t):
        return 3.0 - 5.0 * u(t) + 2.0 * r(t - 1.0)

    return {
        'g(t)': '$3 - 5u(t) + 2r(t-1)$',
        'g(-1)': float(g(-1.0)),
        'g(0.5)': float(g(0.5)),
        'g(3)': float(g(3.0)),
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
