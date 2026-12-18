"""Problema 19.25 (Alexander y Sadiku, 3.ª ed., sección 19.3): una red resistiva con parámetros y dados.

[y] = [1, −0.5; −0.5, 1.5] S es recíproca: la red más simple es su equivalente π, con −y12 = 0.5 S en serie (2 Ω), y11
+ y12 = 0.5 S en el puerto 1 (2 Ω) e y22 + y12 = 1 S en el puerto 2 (1 Ω).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    y = np.array([[1.0, -0.5], [-0.5, 1.5]])
    ya, yb, yc = y[0, 0] + y[0, 1], -y[0, 1], y[1, 1] + y[0, 1]  # derivación 1, serie, derivación 2
    return {
        'R derivación en el puerto 1 [Ω]': float(1 / ya),
        'R en serie [Ω]': float(1 / yb),
        'R derivación en el puerto 2 [Ω]': float(1 / yc),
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
