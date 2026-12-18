"""Problema 16.31 (Alexander y Sadiku, 3.ª ed., sección 16.4): H(s) a partir de la respuesta al escalón.

La respuesta al escalón unitario es 10cos 2t: Y(s) = 10s/(s² + 4) y X(s) = 1/s, así que

    H(s) = Y/X = s·10s/(s² + 4) = 10s²/(s² + 4)
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(s)': r'$\frac{10s^{2}}{s^{2} + 4}$',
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
