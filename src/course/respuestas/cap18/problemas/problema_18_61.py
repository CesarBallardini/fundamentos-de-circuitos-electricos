"""Problema 18.61 (Alexander y Sadiku, 3.ª ed., sección 18.7): transformada de (2 + cos ω0t)x(t).

y(t) = (2 + cos ω0t)·x(t).

Planteo: Linealidad y propiedad de modulación: cos ω0t·x(t) ⇔ ½[X(ω − ω0) + X(ω + ω0)].

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Y(ω)': r'$2X(\omega) + \tfrac{1}{2}\left[X(\omega - \omega_0) + X(\omega + \omega_0)\right]$',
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
