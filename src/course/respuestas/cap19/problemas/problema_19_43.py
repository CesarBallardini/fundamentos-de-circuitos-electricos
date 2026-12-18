"""Problema 19.43 (Alexander y Sadiku, 3.ª ed., sección 19.5): matrices T de una Z en serie y de una Y en derivación.

Figura 19.98: a) Una impedancia Z en serie: V1 = V2 − Z·I2 e I1 = −I2, así que A = 1, B = Z, C = 0 y D = 1. b) Una
admitancia Y en derivación: V1 = V2 e I1 = Y·V2 − I2, así que A = 1, B = 0, C = Y y D = 1. Las dos cumplen AD − BC = 1.
Las respuestas son las matrices.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) matriz T': '$\\begin{bmatrix} 1 & \\mathbf{Z} \\\\ 0 & 1 \\end{bmatrix}$',
        'b) matriz T': '$\\begin{bmatrix} 1 & 0 \\\\ \\mathbf{Y} & 1 \\end{bmatrix}$',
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
