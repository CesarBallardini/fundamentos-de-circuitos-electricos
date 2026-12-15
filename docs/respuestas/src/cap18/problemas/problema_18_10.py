"""Problema 18.10 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): exponenciales recortadas.

a) Exponencial decreciente e^(−t) desde t = 0; b) e^(−|t|) sólo entre −1 y 1.

Planteo: a) ∫ e^(−(1 + jω)t) dt de 0 a ∞; b) señal par: 2 Re ∫ e^(−(1 − jω)t) dt entre 0 y 1.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) X(ω)': r'$\dfrac{1}{1 + j\omega}$',
        'b) Y(ω)': (
            r'$\dfrac{2\left[1 - e^{-1}(\cos\omega - \omega\operatorname{sen}\omega)\right]}{1 + '
            r'\omega^{2}}$'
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
