"""Problema 19.54 (Alexander y Sadiku, 3.ª ed., sección 19.6): parámetros de transmisión desde los y.

Se despeja V1 de la segunda ecuación y, V1 = −(y22/y21)·V2 + (1/y21)·I2, y se reemplaza en la primera, I1 =
−(Δy/y21)·V2 + (y11/y21)·I2. Comparando con V1 = A·V2 − B·I2 e I1 = C·V2 − D·I2 resultan los cuatro. Las respuestas
son las fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'A': '$-\\frac{\\mathbf{y}_{22}}{\\mathbf{y}_{21}}$',
        'B [Ω]': '$-\\frac{1}{\\mathbf{y}_{21}}$',
        'C [S]': '$-\\frac{\\Delta_y}{\\mathbf{y}_{21}}$',
        'D': '$-\\frac{\\mathbf{y}_{11}}{\\mathbf{y}_{21}}$',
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
