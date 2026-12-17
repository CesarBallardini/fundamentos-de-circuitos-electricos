"""Problema 18.51 (Alexander y Sadiku, 3.ª ed., sección 18.4): energía disipada en un RL serie.

10e^(−t)u(t) V sobre 2 Ω en serie con 1 H; energía disipada en el resistor.

Planteo: I = 10/((1 + jω)(2 + jω)), i = 10(e^(−t) − e^(−2t))u(t); W = 2 ∫ i² dt = 200(½ − ⅔ + ¼) = 50/3.

La energía se obtiene de las fracciones parciales: ∫ e^(p_j t)e^(p_k t) dt de 0 a ∞ = −1/(p_j + p_k).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 2.0  # Ω
    polos = np.array([-1.0, -2.0])  # de I(s) = 10/((s + 1)(s + 2))
    residuos = 10 / np.array([polos[0] - polos[1], polos[1] - polos[0]])  # i = Σ k e^(pt)
    W = R * np.sum(np.outer(residuos, residuos) / -(polos[:, None] + polos[None, :]))
    return {'W [J]': W}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
