"""Problema 8.22 (Alexander y Sadiku, 3.ª ed., sección 8.4): C y L a partir de la ecuación característica.

RLC paralelo con R = 2 kΩ cuya ecuación característica es s² + 100s + 10⁶ = 0. En paralelo es
s² + s/(RC) + 1/(LC) = 0: 1/(RC) = 100 da C y 1/(LC) = 10⁶ da L.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 2e3  # Ω
    C = 1 / (100 * R)  # F
    L = 1 / (1e6 * C)  # H
    return {'C [µF]': C * 1e6, 'L [H]': L}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
