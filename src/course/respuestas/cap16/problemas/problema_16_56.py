"""Problema 16.56 (Alexander y Sadiku, 3.ª ed., sección 16.6): síntesis de un pasabanda de segundo orden.

Un resistor R en serie y L ∥ C en derivación dan V2/V1 = (s/(RC))/(s² + s/(RC) + 1/(LC)). Para igualarla a
2s/(s² + 2s + 6) hace falta 1/(RC) = 2 y 1/(LC) = 6; con R = 1 kΩ (elegido) resultan C y L.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 1e3  # elegido
    Cap = 1.0 / (2.0 * R)  # 1/(RC) = 2
    L = 1.0 / (6.0 * Cap)  # 1/(LC) = 6
    return {
        'L [H]': L,
        'C [µF]': Cap * 1e6,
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
