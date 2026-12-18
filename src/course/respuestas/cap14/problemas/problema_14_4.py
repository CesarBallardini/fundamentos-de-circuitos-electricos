"""Problema 14.4 (Alexander y Sadiku, 3.ª ed., sección 14.2): pasabajas y pasaaltas RLC.

a) L en serie y, a la salida, C en paralelo con R. Con Z = R ∥ (1/jωC) = R/(1 + jωRC), el divisor da
H = Z/(jωL + Z) = R/(R − ω²RLC + jωL), un pasabajas de segundo orden.
b) C en serie y, a la salida, R en serie con L. Con Z = R + jωL, H = Z/(Z + 1/jωC) = jωC·Z/(1 + jωC·Z) =
(jωRC − ω²LC)/(1 − ω²LC + jωRC), un pasaaltas. Las dos respuestas son expresiones y se escriben como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) H(ω)': r'$\frac{R}{R - \omega^2 RLC + j\omega L}$',
        'b) H(ω)': r'$\frac{j\omega RC - \omega^2 LC}{1 - \omega^2 LC + j\omega RC}$',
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
