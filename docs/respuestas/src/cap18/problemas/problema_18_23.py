"""Problema 18.23 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): propiedades con 10/((2 + jω)(5 + jω)).

Propiedades con F(ω) = 10/((2 + jω)(5 + jω)).

Planteo: a) escalamiento con a = −3: (1/3)F(−ω/3); b) f(2(t − ½)): ½e^(−jω/2)F(ω/2); c) modulación; d) jωF; e) F/jω
+ πF(0)δ(ω), con F(0) = 1.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) f(−3t)': r'$\dfrac{30}{(6 - j\omega)(15 - j\omega)}$',
        'b) f(2t − 1)': r'$\dfrac{20e^{-j\omega/2}}{(4 + j\omega)(10 + j\omega)}$',
        'c) f(t) cos 2t': (
            r'$\dfrac{5}{(2 + j(\omega - 2))(5 + j(\omega - 2))} + \dfrac{5}{(2 + j(\omega + 2))(5 '
            r'+ j(\omega + 2))}$'
        ),
        'd) df/dt': r'$\dfrac{j10\omega}{(2 + j\omega)(5 + j\omega)}$',
        'e) integral de f': r'$\dfrac{10}{j\omega(2 + j\omega)(5 + j\omega)} + \pi\delta(\omega)$',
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
