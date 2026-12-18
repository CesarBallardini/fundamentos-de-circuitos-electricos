"""Problema 19.24 (Alexander y Sadiku, 3.ª ed., sección 19.3): equivalente π de una red recíproca.

[y] = [1/2, −1/4; −1/4, 3/8] S es recíproca: su equivalente π tiene −y12 en la rama serie y y11 + y12 y y22 + y12 en
las derivaciones. Las resistencias son las inversas: 4 Ω en serie, 4 Ω en el puerto 1 y 8 Ω en el puerto 2.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    y = np.array([[1 / 2, -1 / 4], [-1 / 4, 3 / 8]])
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
