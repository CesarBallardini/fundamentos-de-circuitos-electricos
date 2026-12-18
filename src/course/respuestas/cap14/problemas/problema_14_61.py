"""Problema 14.61 (Alexander y Sadiku, 3.ª ed., sección 14.8): divisores RC con un seguidor.

a) R en serie y C a tierra, seguido de un seguidor de tensión; b) C en serie y R a tierra, con el seguidor. El
seguidor no carga al divisor: Vo = V(+), así que a) H = (1/sC)/(R + 1/sC) = 1/(1 + sRC) y
b) H = R/(R + 1/sC) = sRC/(1 + sRC). Las dos respuestas son expresiones y se escriben como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'a) H(s)': r'$\frac{1}{1 + sRC}$', 'b) H(s)': r'$\frac{sRC}{1 + sRC}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
