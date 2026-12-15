"""Problema 18.31 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): entrada desde la salida y h(t).

Entrada x(t) a partir de la salida y de la respuesta al impulso, X = Y/H.

Planteo: X = Y/H: a) (1/(a + jω)²)/(1/(a + jω)); b) H = 1; c) H = 2/jω (sgn), X = jω/(2(a + jω)) = ½ − (a/2)/(a +
jω).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) x(t)': '$e^{-at}u(t)$',
        'b) x(t)': '$u(t + 1) - u(t - 1)$',
        'c) x(t)': r'$\tfrac{1}{2}\delta(t) - \tfrac{a}{2}e^{-at}u(t)$',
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
