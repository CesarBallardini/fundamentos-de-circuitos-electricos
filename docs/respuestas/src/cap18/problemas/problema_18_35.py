"""Problema 18.35 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): propiedades con 1/(2 + jω).

Propiedades con F(ω) = 1/(2 + jω), es decir f = e^(−2t)u(t).

Planteo: a) f(3(t − 1/3)): (1/3)e^(−jω/3)F(ω/3); b) modulación; c) jωF; d) convolución: F²; e) j dF/dω. Nota: d) y
e) coinciden: e^(−2t)u(t) convolucionada consigo misma es t e^(−2t)u(t).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) X(ω)': r'$\dfrac{e^{-j\omega/3}}{6 + j\omega}$',
        'b) Y(ω)': (
            r'$\dfrac{1}{2}\left[\dfrac{1}{2 + j(\omega - 5)} + \dfrac{1}{2 + j(\omega + '
            r'5)}\right]$'
        ),
        'c) Z(ω)': r'$\dfrac{j\omega}{2 + j\omega}$',
        'd) H(ω)': r'$\dfrac{1}{(2 + j\omega)^{2}}$',
        'e) I(ω)': r'$\dfrac{1}{(2 + j\omega)^{2}}$',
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
