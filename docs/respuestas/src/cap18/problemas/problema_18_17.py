"""Problema 18.17 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): senoides que empiezan en t = 0.

a) cos 2t u(t); b) sen 10t u(t).

Planteo: Modulación del escalón: cos ω0t u(t) ⇔ ½[U(ω − ω0) + U(ω + ω0)] con U = πδ(ω) + 1/jω; igual para el seno
con 1/2j. Nota: Transformadas en el sentido de límite.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(ω)': (
            r'$\dfrac{\pi}{2}\left[\delta(\omega - 2) + \delta(\omega + 2)\right] + '
            r'\dfrac{j\omega}{4 - \omega^{2}}$'
        ),
        'b) F(ω)': (
            r'$\dfrac{\pi}{2j}\left[\delta(\omega - 10) - \delta(\omega + 10)\right] + '
            r'\dfrac{10}{100 - \omega^{2}}$'
        ),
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
