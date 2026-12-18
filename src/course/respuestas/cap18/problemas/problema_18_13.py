"""Problema 18.13 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): senoides, portadora modulada y rampa.

a) cos(at − π/3) para todo t; b) sen πt desde t = −1; c) (1 + A sen at) cos bt; d) 1 − t entre 0 y 4.

Planteo: a) y c) senoides eternas: cada e^(jω0t) da 2πδ(ω − ω0); b) sen πt u(t + 1) = −sen π(t + 1) u(t + 1), par
de sen ω0t u(t) y corrimiento de −1 s; d) por partes entre 0 y 4. Nota: a, b y c son transformadas en el sentido de
límite (señales de energía infinita). En c, A sen at cos bt = (A/2)[sen(a + b)t + sen(a − b)t].

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(ω)': r'$\pi\left[e^{-j\pi/3}\delta(\omega - a) + e^{j\pi/3}\delta(\omega + a)\right]$',
        'b) G(ω)': (
            r'$\dfrac{\pi}{2j}\left[\delta(\omega - \pi) - \delta(\omega + \pi)\right] - '
            r'\dfrac{\pi e^{j\omega}}{\pi^{2} - \omega^{2}}$'
        ),
        'c) H(ω)': (
            r'$\pi\left[\delta(\omega - b) + \delta(\omega + b)\right] + '
            r'\dfrac{A\pi}{2j}\left[\delta(\omega - a - b) - \delta(\omega + a + b) + '
            r'\delta(\omega - a + b) - \delta(\omega + a - b)\right]$'
        ),
        'd) I(ω)': r'$\dfrac{1 - j\omega - (1 + j3\omega)e^{-j4\omega}}{\omega^{2}}$',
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
