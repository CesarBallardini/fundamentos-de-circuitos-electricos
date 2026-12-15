"""Problema 19.53 (Alexander y Sadiku, 3.ª ed., sección 19.6): parámetros z desde los de transmisión.

Con I2 = 0, V1 = A·V2 e I1 = C·V2 dan z11 = A/C y z21 = 1/C. Con I1 = 0, la segunda ecuación da V2 = D·I2/C, y la
primera, V1 = (AD/C − B)·I2. Existen si C ≠ 0. Las respuestas son las fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'z11 [Ω]': '$\\frac{\\mathbf{A}}{\\mathbf{C}}$',
        'z12 [Ω]': '$\\frac{\\mathbf{A}\\mathbf{D} - \\mathbf{B}\\mathbf{C}}{\\mathbf{C}}$',
        'z21 [Ω]': '$\\frac{1}{\\mathbf{C}}$',
        'z22 [Ω]': '$\\frac{\\mathbf{D}}{\\mathbf{C}}$',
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
